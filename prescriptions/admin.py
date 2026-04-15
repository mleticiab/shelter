from django.contrib import admin
from . import models


class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('child', 'medicine',)
    search_fields = ('child',)

admin.site.register(models.Prescription, PrescriptionAdmin)
