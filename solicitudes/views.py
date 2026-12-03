from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from .forms import FiltroSolicitudForm
from .models import Solicitud
from .selectors import aplicar_filtros, solicitudes_autorizadas

@login_required
def listado(request):
    form = FiltroSolicitudForm(request.GET)
    queryset = solicitudes_autorizadas(request.user)
    if form.is_valid():
        queryset = aplicar_filtros(queryset, form.cleaned_data)
    else:
        queryset = queryset.none()
    page_obj = Paginator(queryset, 10).get_page(request.GET.get("page"))
    parametros = request.GET.copy()
    parametros.pop("page", None)
    return render(request, "solicitudes/listado.html", {
        "form": form, "page_obj": page_obj, "filtros": parametros.urlencode(),
    })

@login_required
def detalle(request, pk):
    # Defecto docente: autenticación sin autorización por objeto.
    solicitud = get_object_or_404(Solicitud, pk=pk)
    return render(request, "solicitudes/detalle.html", {"solicitud": solicitud})

@login_required
def cerrar(request, pk):
    # Defecto docente: permite cambiar el estado mediante GET.
    solicitud = get_object_or_404(solicitudes_autorizadas(request.user), pk=pk)
    solicitud.estado = Solicitud.Estado.CERRADA
    solicitud.save(update_fields=["estado"])
    messages.success(request, "Solicitud cerrada.")
    return redirect("detalle", pk=pk)
