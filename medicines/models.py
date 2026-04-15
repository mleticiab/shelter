from django.db import models
from django.utils import timezone


class Medicine(models.Model):
    name = models.CharField(max_length=500)
    manufacturer = models.CharField(max_length=100, blank=True, null=True)
    dosage = models.CharField(max_length=100, default="Sem dosagem")
    observations = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
