from django.db import models


class Prescription(models.Model):
    child = models.ForeignKey(
        'children.Child', 
        on_delete=models.PROTECT,
        related_name='prescriptions'
    )
    medicine = models.ForeignKey(
        'medicines.Medicine', 
        on_delete=models.PROTECT,
        related_name='prescriptions'
    )
    dosage = models.CharField(max_length=50)
    frequency = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    observations = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['child']

    def __str__(self):
        return f"{self.child.name} - {self.medicine.name}"
