from django.urls import path
from . import views

urlpatterns = [
    path('children/list/', views.ChildListView.as_view(), name='child_list'),
    path('children/create/', views.ChildCreateView.as_view(), name='child_create'),
    path('children/<int:pk>/detail/', views.ChildDetailView.as_view(), name='child_detail'),
    path('children/<int:pk>/update/', views.ChildUpdateView.as_view(), name='child_update'),
    path('children/<int:pk>/delete/', views.ChildDeleteView.as_view(), name='child_delete'),
]
