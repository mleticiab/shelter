from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class MedicineListView(ListView):
    model = models.Medicine
    template_name = 'medicine_list.html'
    context_object_name = 'medicines'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    name = self.request.GET.get('name')

    if name:
        queryset = queryset.filter(name__icontains=name)

    return queryset


class MedicineCreateView(CreateView):
    model = models.Medicine
    template_name = 'medicine_create.html'
    form_class = forms.MedicineForm
    success_url = reverse_lazy('medicine_list')


class MedicineDetailView(DetailView):
    model = models.Medicine
    template_name = 'medicine_detail.html'


class MedicineUpdateView(UpdateView):
    model = models.Medicine
    template_name = 'medicine_update.html'
    form_class = forms.MedicineForm
    success_url = reverse_lazy('medicine_list')


class MedicineDeleteView(DeleteView):
    model = models.Medicine
    template_name = 'medicine_delete.html'
    success_url = reverse_lazy('medicine_list')
