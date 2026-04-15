from django.contrib import admin
from .models import Medicine


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'dosage', 'manufacturer', 'get_child')
    list_filter = ('manufacturer',)
    search_fields = ('name',)

    def get_child(self, obj):
        return obj.child.name if obj.child else '-'

    get_child.short_description = 'Criança'
