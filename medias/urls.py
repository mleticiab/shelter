from django.urls import path
from . import views

urlpatterns = [
    path('medias/list/', views.MediaListView.as_view(), name='media_list'),
    path('medias/create/', views.MediaCreateView.as_view(), name='media_create'),
    path('medias/<int:pk>/detail/', views.MediaDetailView.as_view(), name='media_detail'),
    path('medias/<int:pk>/update/', views.MediaUpdateView.as_view(), name='media_update'),
    path('medias/<int:pk>/delete/', views.MediaDeleteView.as_view(), name='media_delete'),
]
