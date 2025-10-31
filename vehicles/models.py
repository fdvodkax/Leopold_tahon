from django.db import models


class Client(models.Model):
    full_name = models.CharField("Nom complet", max_length=150)
    email = models.EmailField("Email", blank=True)
    phone = models.CharField("Téléphone", max_length=30, blank=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self) -> str:
        return self.full_name


class Vehicle(models.Model):
    make = models.CharField("Marque", max_length=100)
    model = models.CharField("Modèle", max_length=100)
    year = models.PositiveIntegerField("Année")
    mileage_km = models.PositiveIntegerField("Kilométrage (km)", default=0)
    price_eur = models.DecimalField("Prix (€)", max_digits=10, decimal_places=2)
    registration_number = models.CharField(
        "Immatriculation",
        max_length=20,
        unique=True,
        help_text="Plaque d'immatriculation ou numéro d'identification",
    )
    client = models.ForeignKey(
        Client,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="vehicles",
    )
    status = models.CharField(
        "Statut",
        max_length=20,
        choices=[
            ("available", "Disponible"),
            ("sold", "Vendu"),
            ("maintenance", "En maintenance"),
        ],
        default="available",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.make} {self.model} ({self.year})"


