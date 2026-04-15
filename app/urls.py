from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('', include('children.urls')),
    path('', include('caregivers.urls')),
    path('', include('medicines.urls')),
    path('', include('prescriptions.urls')),
    path('', include('reports.urls')),
    path('', include('notifications.urls')),
    path('', include('medias.urls')),
]
