from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class ReportListView(ListView):
    model = models.Report
    template_name = 'report_list.html'
    context_object_name = 'reports'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    caregiver = self.request.GET.get('caregiver')
    name = self.request.GET.get('name')

    if name:
        queryset = queryset.filter(child__name__icontains=name)

    if caregiver:
        queryset = queryset.filter(caregiver__name__icontains=caregiver)

    queryset = queryset.order_by('-created_at')

    return queryset


class ReportCreateView(CreateView):
    model = models.Report
    template_name = 'report_create.html'
    form_class = forms.ReportForm
    success_url = reverse_lazy('report_list')


class ReportDetailView(DetailView):
    model = models.Report
    template_name = 'report_detail.html'
