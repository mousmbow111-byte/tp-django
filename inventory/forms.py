from django import forms
from .models import Equipement

class EquipementForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = '__all__'
