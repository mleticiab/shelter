from django.contrib import admin
from . import models


class CaregiverAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone',)
    search_fields = ('name',)

admin.site.register(models.Caregiver, CaregiverAdmin)
