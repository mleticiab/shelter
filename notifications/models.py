from django.db import models


class Notification(models.Model):
    sender = models.CharField()
    TYPE_CHOICES = [
        ('info', 'Informativo'),
        ('alert', 'Alerta'),
        ('reminder', 'Lembrete'),
        ('update', 'Atualização'),
    ]
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='info')

    title = models.CharField(max_length=255)
    message = models.TextField()

    # Se o usuário já leu ou não
    is_read = models.BooleanField(default=False)

    # Datas
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({'Lido' if self.is_read else 'Não lido'})"