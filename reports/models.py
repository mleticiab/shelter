from django.db import models
from caregivers.models import Caregiver
from medicines.models import Medicine


class Report(models.Model):
    caregivers = models.ManyToManyField(Caregiver, related_name='reports')
    medicines = models.ManyToManyField(Medicine, related_name='reports')
    report = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    observations = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Relatório de {self.caregivers.name}"
