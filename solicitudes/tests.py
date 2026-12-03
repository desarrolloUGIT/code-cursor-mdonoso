from datetime import date
from django.contrib.auth import get_user_model
from django.test import TestCase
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
