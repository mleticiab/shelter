from django.contrib import admin
from . import models


class NotificationAdmin(admin.ModelAdmin):
    list_display = ('sender', 'title',)
    search_fields = ('title',)

admin.site.register(models.Notification, NotificationAdmin)
