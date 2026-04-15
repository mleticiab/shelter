from django.contrib import admin
from reports.models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('get_medicines', 'get_child')

    def get_medicines(self, obj):
        return ", ".join([m.name for m in obj.medicine.all()])
    get_medicines.short_description = "Remédios"

    def get_child(self, obj):
        return obj.child.name if obj.child else "-"
    get_child.short_description = "Criança"
