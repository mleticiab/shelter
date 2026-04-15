from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class NotificationListView(ListView):
    model = models.Notification
    template_name = 'notification_list.html'
    context_object_name = 'notifications'
    paginate_by: 10


def get_queryset(self):
    queryset = super().get_queryset()
    child = self.request.GET.get('child')

    if child:
        queryset = queryset.filter(child__name__icontains=child)

    return queryset


class NotificationCreateView(CreateView):
    model = models.Notification
    template_name = 'notification_create.html'
    form_class = forms.NotificationForm
    success_url = reverse_lazy('notification_list')


class NotificationDetailView(DetailView):
    model = models.Notification
    template_name = 'notification_detail.html'


class NotificationDeleteView(DeleteView):
    model = models.Notification
    template_name = 'notification_delete.html'
    success_url = reverse_lazy('notification_list')
