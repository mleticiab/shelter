from django.shortcuts import render
from caregivers.models import Caregiver
from .models import Media 
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class MediaListView(ListView):
    model = models.Media
    template_name = 'media_list.html'
    context_object_name = 'medias'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    child = self.request.GET.get('child')
    caregiver = self.request.GET.get('caregiver')

    if child:
        queryset = queryset.filter(child__name__icontains=child)

    if caregiver:
        queryset = queryset.filter(caregiver__name__icontains=caregiver)

    return queryset

def media_list(request):
    name = request.GET.get('name')
    caregiver_id = request.GET.get('caregiver')

    queryset = Media.objects.all().order_by('-created_at')

    if name:
        queryset = queryset.filter(child__name__icontains=name)

    if caregiver_id:
        queryset = queryset.filter(caregiver__id=caregiver_id)

    caregivers = Caregiver.objects.all()

    return render(request, 'media/media_list.html', {
        'medias': queryset,
        'caregivers': caregivers
    })


class MediaCreateView(CreateView):
    model = models.Media
    template_name = 'media_create.html'
    form_class = forms.MediaForm
    success_url = reverse_lazy('media_list')


class MediaDetailView(DetailView):
    model = models.Media
    template_name = 'media_detail.html'


class MediaUpdateView(UpdateView):
    model = models.Media
    template_name = 'media_update.html'
    form_class = forms.MediaForm
    success_url = reverse_lazy('media_list')


class MediaDeleteView(DeleteView):
    model = models.Media
    template_name = 'media_delete.html'
    success_url = reverse_lazy('media_list')
