from django import forms
from .models import Campana

class CampanaForm(forms.ModelForm):
    class Meta:
        model = Campana
        fields = ["nombre", "descripcion", "fecha_inicio", "fecha_termino", "participantes"]
        widgets = {
            "fecha_inicio": forms.DateInput(attrs={"type": "date"}),
            "fecha_termino": forms.DateInput(attrs={"type": "date"}),
        }