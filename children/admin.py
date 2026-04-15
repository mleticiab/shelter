from django.contrib import admin
from . import models


class ChildAdmin(admin.ModelAdmin):
    list_display = ['name', 'show_medicines']
    def show_medicines(self, obj):
        return ", ".join([m.name for m in obj.medicines.all()])
    show_medicines.short_description = "Medicamentos"

admin.site.register(models.Child, ChildAdmin)
