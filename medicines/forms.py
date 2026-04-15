from django import forms
from . import models


class MedicineForm(forms.ModelForm):

    class Meta:
        model = models.Medicine
        fields = ['name', 'manufacturer', 'observations',]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'manufacturer': forms.TextInput(attrs={'class': 'form-control'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

        labels = {
            'name': 'Nome',
            'manufacturer': 'Fabricante',
            'medicines': 'Medicamentos',
            'observations': 'Observações',
        }
