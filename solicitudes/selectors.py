from .models import Solicitud

def solicitudes_autorizadas(usuario):
    return Solicitud.objects.filter(propietario=usuario)

def aplicar_filtros(queryset, datos):
    if datos.get("estado"):
        queryset = queryset.filter(estado=datos["estado"])
    if datos.get("desde"):
        queryset = queryset.filter(fecha__gte=datos["desde"])
    if datos.get("hasta"):
        queryset = queryset.filter(fecha__lte=datos["hasta"])
    return queryset.order_by("-fecha", "-pk")
