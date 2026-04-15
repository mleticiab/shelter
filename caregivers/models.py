from django.db import models


class Caregiver(models.Model):
    name = models.CharField(max_length=500)
    phone = models.CharField(max_length=20, blank=True, null=True)
    entry_date = models.DateField()

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
