from django import forms
from . import models


class PrescriptionForm(forms.ModelForm):

    class Meta:
        model = models.Prescription
        fields = ['child', 'medicine', 'dosage', 'frequency', 'start_date', 'end_date', 'observations',]
        widgets = {
            'child': forms.TextInput(attrs={'class': 'form-control'}),
            'medicine': forms.Select(attrs={'class': 'form-control'}),
            'dosage': forms.TextInput(attrs={'class': 'form-control'}),
            'frequency': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateTimeInput(attrs={
                'type': 'date',
                'class': 'form-control'}),
            'end_date': forms.DateTimeInput(attrs={
                'type': 'date',
                'class': 'form-control'}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

        labels = {
            'child': 'Criança',
            'medicine': 'Medicamentos',
            'dosage': 'Dosagem (em ml)',
            'frequency': 'Frequência (ao dia)',
            'start_date': 'Data Inicial',
            'end_date': 'Data Final',
            'observations': 'Observações',
        }
