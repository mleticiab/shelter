from django.urls import path
from . import views

urlpatterns = [
    path('reports/list/', views.ReportListView.as_view(), name='report_list'),
    path('reports/create/', views.ReportCreateView.as_view(), name='report_create'),
    path('report/<int:pk>/detail/', views.ReportDetailView.as_view(), name='report_detail'),
]
