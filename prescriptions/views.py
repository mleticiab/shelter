from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class PrescriptionListView(ListView):
    model = models.Prescription
    template_name = 'prescription_list.html'
    context_object_name = 'prescriptions'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    child = self.request.GET.get('child')

    if child:
        queryset = queryset.filter(child__name__icontains=child)

    return queryset


class PrescriptionCreateView(CreateView):
    model = models.Prescription
    template_name = 'prescription_create.html'
    form_class = forms.PrescriptionForm
    success_url = reverse_lazy('prescription_list')


class PrescriptionDetailView(DetailView):
    model = models.Prescription
    template_name = 'prescription_detail.html'


class PrescriptionUpdateView(UpdateView):
    model = models.Prescription
    template_name = 'prescription_update.html'
    form_class = forms.PrescriptionForm
    success_url = reverse_lazy('prescription_list')


class PrescriptionDeleteView(DeleteView):
    model = models.Prescription
    template_name = 'prescription_delete.html'
    success_url = reverse_lazy('prescription_list')
