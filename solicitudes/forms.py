from django import forms
from .models import Solicitud

class FiltroSolicitudForm(forms.Form):
    estado = forms.ChoiceField(
        required=False, choices=[("", "Todos")] + list(Solicitud.Estado.choices)
    )
    desde = forms.DateField(
        required=False, input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )
    hasta = forms.DateField(
        required=False, input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )

    def clean(self):
        datos = super().clean()
        desde, hasta = datos.get("desde"), datos.get("hasta")
        if desde and hasta and desde > hasta:
            raise forms.ValidationError("Desde no puede ser posterior a hasta.")
        return datos
