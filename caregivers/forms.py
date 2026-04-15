from django import forms
from . import models


class CaregiverForm(forms.ModelForm):

    class Meta:
        model = models.Caregiver
        fields = ['name', 'phone', 'entry_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={
                'type': 'tel',
                'placeholder': '(82) 99999-9999',
                'class': 'form-control'}),
            'entry_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'})
        }
        labels = {
            'name': 'Nome',
            'phone': 'Telefone',
            'entry_date': 'Data de entrada',
        }
