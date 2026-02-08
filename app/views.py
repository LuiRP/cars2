from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy, reverse
from .models import Client


# Create your views here.
class ClientListView(ListView):
    paginate_by = 2
    model = Client
    template_name = "clients/client_list.html"


class ClientDetailView(DetailView):
    model = Client
    template_name = "clients/client_detail.html"


class ClientCreateView(CreateView):
    model = Client
    fields = "__all__"
    template_name = "clients/client_form.html"

    def get_success_url(self):
        return reverse("client-detail", kwargs={"pk": self.object.id})


class ClientUpdateView(UpdateView):
    model = Client
    fields = "__all__"
    template_name = "clients/client_form.html"

    def get_success_url(self):
        return reverse("client-detail", kwargs={"pk": self.object.id})


class ClientDeleteView(DeleteView):
    model = Client
    success_url = reverse_lazy("client-list")
    template_name = "clients/client_confirm_delete.html"
