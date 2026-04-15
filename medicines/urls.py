from django.urls import path
from . import views

urlpatterns = [
    path('medicines/list/', views.MedicineListView.as_view(), name='medicine_list'),
    path('medicines/create/', views.MedicineCreateView.as_view(), name='medicine_create'),
    path('medicines/<int:pk>/detail/', views.MedicineDetailView.as_view(), name='medicine_detail'),
    path('medicines/<int:pk>/update/', views.MedicineUpdateView.as_view(), name='medicine_update'),
    path('medicines/<int:pk>/delete/', views.MedicineDeleteView.as_view(), name='medicine_delete'),
]
