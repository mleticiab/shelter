from django.contrib import admin
from . import models


class MediaAdmin(admin.ModelAdmin):
    list_display = ('child', 'photo', 'caregiver',)
    search_fields = ('child',)

admin.site.register(models.Media, MediaAdmin)
