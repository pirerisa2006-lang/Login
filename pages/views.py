from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .forms import PageCreateForm, PageForm
from .mixins import LoginPromptMixin, LoginRequiredMixin, OwnerQuerySetMixin
from .models import Page


# Lista y detalle: solo con sesión iniciada (si no, se muestra el botón de login)
# y solo las páginas del propio usuario.
class PageListView(LoginPromptMixin, OwnerQuerySetMixin, ListView):
    model = Page


class PageDetailView(LoginPromptMixin, OwnerQuerySetMixin, DetailView):
    model = Page


# Vistas protegidas con el mixin de identificación
class PageCreate(LoginRequiredMixin, CreateView):
    model = Page
    form_class = PageCreateForm
    success_url = reverse_lazy('pages:pages')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PageUpdate(LoginRequiredMixin, OwnerQuerySetMixin, UpdateView):
    model = Page
    form_class = PageForm
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse('pages:update', args=[self.object.pk]) + '?ok'


class PageDelete(LoginRequiredMixin, OwnerQuerySetMixin, DeleteView):
    model = Page
    success_url = reverse_lazy('pages:pages')
