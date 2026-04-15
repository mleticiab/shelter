from django.urls import path
from . import views

urlpatterns = [
    path('notifications/list/', views.NotificationListView.as_view(), name='notification_list'),
    path('notifications/create/', views.NotificationCreateView.as_view(), name='notification_create'),
    path('notifications/<int:pk>/detail/', views.NotificationDetailView.as_view(), name='notification_detail'),
    path('notifications/<int:pk>/delete/', views.NotificationDeleteView.as_view(), name='notification_delete'),
]
