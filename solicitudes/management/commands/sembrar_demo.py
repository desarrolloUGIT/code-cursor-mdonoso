from datetime import timedelta
from getpass import getpass
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from solicitudes.models import Solicitud

class Command(BaseCommand):
    help = "Crea ana y bruno con 12 solicitudes cada uno; no reinicia usuarios existentes."

    def handle(self, *args, **options):
        clave = getpass("Clave local para usuarios nuevos (no se muestra): ")
        try:
            validate_password(clave)
        except ValidationError as exc:
            raise CommandError("; ".join(exc.messages))
        for nombre in ("ana", "bruno"):
            usuario, creado = get_user_model().objects.get_or_create(username=nombre)
            if creado:
                usuario.set_password(clave)
                usuario.save()
            for numero in range(1, 13):
                Solicitud.objects.get_or_create(
                    propietario=usuario, titulo=f"Solicitud {numero} de {nombre}",
                    defaults={
                        "descripcion": "Datos ficticios para el laboratorio.",
                        "fecha": timezone.localdate() - timedelta(days=numero),
                    },
                )
        self.stdout.write(self.style.SUCCESS("Datos listos. Usuarios: ana y bruno."))
        self.stdout.write("Las claves de usuarios existentes se conservan.")
