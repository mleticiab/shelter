from django import forms
from . import models


class ReportForm(forms.ModelForm):

    class Meta:
        model = models.Report
        fields = ['caregivers', 'medicines', 'report', 'observations',]
        widgets = {
            'caregivers': forms.Select(attrs={'class': 'form-control'}),
            'medicines': forms.Select(attrs={'class': 'form-control'}),
            'report': forms.Textarea(attrs={'class': 'form-control', 'rows': 20}),
            'observations': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

        labels = {
            'caregivers': 'Cuidadores(as)',
            'medicines': 'Medicamentos',
            'report': 'Relatório',
            'observations': 'Observações',
        }
