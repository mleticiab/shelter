from django.db import models
from medicines.models import Medicine


class Child(models.Model):
    name = models.CharField(max_length=500)
    date_of_birth = models.DateField()
    entry_date = models.DateField()
    medicines = models.ManyToManyField('medicines.Medicine', related_name='children')
    gender = models.CharField(
    max_length=10,
    choices=[('M', 'Masculino'), ('F', 'Feminino'), ('O', 'Outro')],
    )
    allergies = models.TextField(blank=True, null=True)
    medical_conditions = models.TextField(blank=True, null=True)
    doctor_name = models.CharField(max_length=100, blank=True, null=True)
    doctor_contact = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
