from django.contrib import admin
from .models import Vehicle, Client


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        "registration_number",
        "make",
        "model",
        "year",
        "mileage_km",
        "price_eur",
        "status",
        "client",
    )
    list_filter = ("status", "year")
    search_fields = ("registration_number", "make", "model")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone")
    search_fields = ("full_name", "email", "phone")


