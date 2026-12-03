from django.conf import settings
from django.db import models
from django.utils import timezone

class Solicitud(models.Model):
    class Estado(models.TextChoices):
        ABIERTA = "abierta", "Abierta"
        CERRADA = "cerrada", "Cerrada"

    titulo = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    propietario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha = models.DateField(default=timezone.localdate)
    estado = models.CharField(max_length=10, choices=Estado.choices, default=Estado.ABIERTA)

    class Meta:
        ordering = ["-fecha", "-pk"]

    def __str__(self):
        return self.titulo
