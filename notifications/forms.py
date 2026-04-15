from django import forms
from . import models


class NotificationForm(forms.ModelForm):

    class Meta:
        model = models.Notification
        fields = ['sender', 'title', 'message',]
        widgets = {
            'sender': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
        }

        labels = {
            'sender': 'Nome',
            'title': 'Título',
            'message': 'Mensagem',
        }
