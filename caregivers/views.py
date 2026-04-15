from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class CaregiverListView(ListView):
    model = models.Caregiver
    template_name = 'caregiver_list.html'
    context_object_name = 'caregivers'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    name = self.request.GET.get('name')

    if name:
        queryset = queryset.filter(name__icontains=name)

    return queryset


class CaregiverCreateView(CreateView):
    model = models.Caregiver
    template_name = 'caregiver_create.html'
    form_class = forms.CaregiverForm
    success_url = reverse_lazy('caregiver_list')


class CaregiverDetailView(DetailView):
    model = models.Caregiver
    template_name = 'caregiver_detail.html'


class CaregiverUpdateView(UpdateView):
    model = models.Caregiver
    template_name = 'caregiver_update.html'
    form_class = forms.CaregiverForm
    success_url = reverse_lazy('caregiver_list')


class CaregiverDeleteView(DeleteView):
    model = models.Caregiver
    template_name = 'caregiver_delete.html'
    success_url = reverse_lazy('caregiver_list')
