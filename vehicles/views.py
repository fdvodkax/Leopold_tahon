from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Vehicle, Client


class VehicleListView(LoginRequiredMixin, ListView):
    model = Vehicle
    template_name = "vehicles/list.html"
    context_object_name = "vehicles"


class VehicleCreateView(LoginRequiredMixin, CreateView):
    model = Vehicle
    fields = [
        "registration_number",
        "make",
        "model",
        "year",
        "mileage_km",
        "price_eur",
        "status",
        "client",
    ]
    template_name = "vehicles/form.html"
    success_url = reverse_lazy("vehicles:list")


class VehicleUpdateView(LoginRequiredMixin, UpdateView):
    model = Vehicle
    fields = [
        "registration_number",
        "make",
        "model",
        "year",
        "mileage_km",
        "price_eur",
        "status",
        "client",
    ]
    template_name = "vehicles/form.html"
    success_url = reverse_lazy("vehicles:list")


class VehicleDeleteView(LoginRequiredMixin, DeleteView):
    model = Vehicle
    template_name = "vehicles/confirm_delete.html"
    success_url = reverse_lazy("vehicles:list")


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    fields = ["full_name", "email", "phone"]
    template_name = "clients/form.html"

    def get_success_url(self):
        next_url = self.request.GET.get("next") or self.request.POST.get("next")
        return next_url or str(reverse_lazy("vehicles:create"))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["next"] = self.request.GET.get("next") or self.request.POST.get("next") or ""
        return context


