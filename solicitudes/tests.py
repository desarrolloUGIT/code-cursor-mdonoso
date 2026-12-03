from datetime import date
from django.contrib.auth import get_user_model
from django.db import connection
from django.test import Client, TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from .forms import FiltroSolicitudForm
from .models import Solicitud

class PruebasIniciales(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ana = get_user_model().objects.create_user(username="ana")
        cls.bruno = get_user_model().objects.create_user(username="bruno")
        cls.propia = Solicitud.objects.create(titulo="Propia", propietario=cls.ana)
        cls.ajena = Solicitud.objects.create(titulo="Ajena", propietario=cls.bruno)

    def test_listado_exige_login(self):
        self.assertEqual(self.client.get(reverse("listado")).status_code, 302)

    def test_listado_solo_propias(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get(reverse("listado"))
        self.assertContains(respuesta, "Propia")
        self.assertNotContains(respuesta, "Ajena")

    def test_rango_invertido(self):
        form = FiltroSolicitudForm({"desde": "2026-12-02", "hasta": "2026-12-01"})
        self.assertFalse(form.is_valid())

    def test_fecha_normalizada(self):
        form = FiltroSolicitudForm({"desde": "2026-12-01"})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["desde"], date(2026, 12, 1))


class PruebasCierreSeguro(TestCase):
    """Criterios de docs/specs/cierre-seguro.md. No relajan el resultado esperado."""

    @classmethod
    def setUpTestData(cls):
        cls.ana = get_user_model().objects.create_user(username="ana")
        cls.bruno = get_user_model().objects.create_user(username="bruno")
        cls.propia = Solicitud.objects.create(titulo="Propia", propietario=cls.ana)
        cls.ajena = Solicitud.objects.create(titulo="Ajena", propietario=cls.bruno)

    def test_ca01_anonimo_detalle_redirige_a_login(self):
        respuesta = self.client.get(reverse("detalle", args=[self.propia.pk]))
        self.assertRedirects(
            respuesta,
            f"{reverse('login')}?next={reverse('detalle', args=[self.propia.pk])}",
        )

    def test_anonimo_cierre_redirige_a_login(self):
        destino = f"{reverse('login')}?next={reverse('cerrar', args=[self.propia.pk])}"
        respuesta = self.client.get(reverse("cerrar", args=[self.propia.pk]))
        self.assertRedirects(respuesta, destino)
        respuesta = self.client.post(reverse("cerrar", args=[self.propia.pk]))
        self.assertRedirects(respuesta, destino)
        self.propia.refresh_from_db()
        self.assertEqual(self.propia.estado, Solicitud.Estado.ABIERTA)

    def test_ca02_propietario_consulta_detalle(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get(reverse("detalle", args=[self.propia.pk]))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Propia")

    def test_ca03_detalle_ajeno_devuelve_404(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get(reverse("detalle", args=[self.ajena.pk]))
        self.assertEqual(respuesta.status_code, 404)

    def test_ca04_get_cierre_devuelve_405_sin_cambiar_estado(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get(reverse("cerrar", args=[self.propia.pk]))
        self.assertEqual(respuesta.status_code, 405)
        self.propia.refresh_from_db()
        self.assertEqual(self.propia.estado, Solicitud.Estado.ABIERTA)

    def test_ca05_post_autorizado_cierra_y_redirige(self):
        self.client.force_login(self.ana)
        respuesta = self.client.post(reverse("cerrar", args=[self.propia.pk]))
        self.assertEqual(respuesta.status_code, 302)
        self.propia.refresh_from_db()
        self.assertEqual(self.propia.estado, Solicitud.Estado.CERRADA)

    def test_ca06_post_ajeno_devuelve_404_sin_cambiar_estado(self):
        self.client.force_login(self.ana)
        respuesta = self.client.post(reverse("cerrar", args=[self.ajena.pk]))
        self.assertEqual(respuesta.status_code, 404)
        self.ajena.refresh_from_db()
        self.assertEqual(self.ajena.estado, Solicitud.Estado.ABIERTA)

    def test_ca07_post_sin_csrf_devuelve_403_sin_cambiar_estado(self):
        cliente = Client(enforce_csrf_checks=True)
        cliente.force_login(self.ana)
        respuesta = cliente.post(reverse("cerrar", args=[self.propia.pk]))
        self.assertEqual(respuesta.status_code, 403)
        self.propia.refresh_from_db()
        self.assertEqual(self.propia.estado, Solicitud.Estado.ABIERTA)

    def test_ca08_repetir_cierre_permanece_cerrada(self):
        self.propia.estado = Solicitud.Estado.CERRADA
        self.propia.save(update_fields=["estado"])
        self.client.force_login(self.ana)
        respuesta = self.client.post(reverse("cerrar", args=[self.propia.pk]))
        self.assertEqual(respuesta.status_code, 302)
        self.propia.refresh_from_db()
        self.assertEqual(self.propia.estado, Solicitud.Estado.CERRADA)

    def test_ca08_repetir_cierre_no_guarda_de_nuevo(self):
        self.propia.estado = Solicitud.Estado.CERRADA
        self.propia.save(update_fields=["estado"])
        self.client.force_login(self.ana)
        with CaptureQueriesContext(connection) as consultas:
            self.client.post(reverse("cerrar", args=[self.propia.pk]))
        escrituras = [
            consulta["sql"]
            for consulta in consultas.captured_queries
            if "solicitudes_solicitud" in consulta["sql"].lower()
            and consulta["sql"].lstrip()[:6].upper() in {"UPDATE", "INSERT"}
        ]
        self.assertEqual(escrituras, [])
