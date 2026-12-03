from django.urls import path
from . import views

urlpatterns = [
    path("", views.listado, name="listado"),
    path("solicitudes/<int:pk>/", views.detalle, name="detalle"),
    path("solicitudes/<int:pk>/cerrar/", views.cerrar, name="cerrar"),
]
