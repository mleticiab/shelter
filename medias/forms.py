from django import forms
from . import models


class MediaForm(forms.ModelForm):

    class Meta:
        model = models.Media
        fields = ['child', 'caregiver', 'photo', 'caption', 'visible_to_all',]
        widgets = {
            'child': forms.Select(attrs={'class': 'form-control'}),
            'caregiver': forms.Select(attrs={'class': 'form-control'}),
            'caption': forms.Select(attrs={'class': 'form-control', 'rows': 2}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'visible_to_all': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

        labels = {
            'child': 'Criança(s)',
            'caregiver': 'Cuidador(a)',
            'caption': 'Legenda',
            'photo': 'Foto',
            'visible_to_all': 'Visível para Todos',
        }
