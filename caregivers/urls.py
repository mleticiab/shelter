from django.urls import path
from . import views

urlpatterns = [
    path('caregivers/list/', views.CaregiverListView.as_view(), name='caregiver_list'),
    path('caregivers/create/', views.CaregiverCreateView.as_view(), name='caregiver_create'),
    path('caregivers/<int:pk>/detail/', views.CaregiverDetailView.as_view(), name='caregiver_detail'),
    path('caregivers/<int:pk>/update/', views.CaregiverUpdateView.as_view(), name='caregiver_update'),
    path('caregivers/<int:pk>/delete/', views.CaregiverDeleteView.as_view(), name='caregiver_delete'),
]