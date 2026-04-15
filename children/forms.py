from django import forms
from . import models


class ChildForm(forms.ModelForm):

    class Meta:
        model = models.Child
        fields = ['name', 'date_of_birth', 'entry_date', 'medicines', 'gender', 'allergies', 'medical_conditions', 'doctor_name', 'doctor_contact']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'}),
            'entry_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'}),
            'medicines': forms.Select(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'allergies': forms.TextInput(attrs={'class': 'form-control'}),
            'medical_conditions': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'doctor_name': forms.TextInput(attrs={'class': 'form-control'}),
            'doctor_contact': forms.TextInput(attrs={
                'type': 'tel',
                'placeholder': '(82) 99999-9999',
                'class': 'form-control'}),
        }

        labels = {
            'name': 'Nome',
            'date_of_birth': 'Data de Nascimento',
            'entry_date': 'Data de entrada',
            'medicines': 'Medicamentos',
            'gender': 'Gênero',
            'allergies': 'Alergias',
            'medical_conditions': 'Condições Médicas',
            'doctor_name': 'Nome do(a) Médico(a)',
            'doctor_contact': 'Contato do(a) Médico(a)',
        }
