from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class ChildListView(ListView):
    model = models.Child
    template_name = 'child_list.html'
    context_object_name = 'children'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    name = self.request.GET.get('name')

    if name:
        queryset = queryset.filter(name__icontains=name)

    return queryset


class ChildCreateView(CreateView):
    model = models.Child
    template_name = 'child_create.html'
    form_class = forms.ChildForm
    success_url = reverse_lazy('child_list')


class ChildDetailView(DetailView):
    model = models.Child
    template_name = 'child_detail.html'


class ChildUpdateView(UpdateView):
    model = models.Child
    template_name = 'child_update.html'
    form_class = forms.ChildForm
    success_url = reverse_lazy('child_list')


class ChildDeleteView(DeleteView):
    model = models.Child
    template_name = 'child_delete.html'
    success_url = reverse_lazy('child_list')
