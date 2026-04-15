from django.db import models
from caregivers.models import Caregiver
from children.models import Child


class Media(models.Model):
    child = models.ForeignKey(Child, on_delete=models.PROTECT, related_name='photos')
    caregiver = models.ForeignKey(Caregiver, on_delete=models.PROTECT, null=True, blank=True, related_name='uploaded_photos')
    
    photo = models.ImageField(upload_to='children_photos/%Y/%m/%d/')
    caption = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    visible_to_all = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Foto de {self.child.name} - {self.created_at.strftime('%d/%m/%Y')}"
