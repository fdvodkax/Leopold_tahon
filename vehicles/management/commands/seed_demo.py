import random
from django.core.management.base import BaseCommand
from vehicles.models import Vehicle, Client


MAKES_MODELS = {
    "Renault": ["Clio", "Megane", "Captur"],
    "Peugeot": ["208", "308", "3008"],
    "Citroën": ["C3", "C4", "C5 Aircross"],
    "Toyota": ["Yaris", "Corolla", "C-HR"],
    "Volkswagen": ["Polo", "Golf", "T-Roc"],
}


class Command(BaseCommand):
    help = "Crée un inventaire de démonstration (clients et véhicules)"

    def add_arguments(self, parser):
        parser.add_argument("--vehicles", type=int, default=10, help="Nombre de véhicules à créer")

    def handle(self, *args, **options):
        num = options["vehicles"]

        # Créer quelques clients
        clients = []
        for i in range(1, 6):
            client, _ = Client.objects.get_or_create(
                full_name=f"Client Démo {i}",
                defaults={
                    "email": f"client{i}@demo.local",
                    "phone": f"06{random.randint(10000000, 99999999)}",
                },
            )
            clients.append(client)

        created = 0
        for _ in range(num):
            make = random.choice(list(MAKES_MODELS.keys()))
            model = random.choice(MAKES_MODELS[make])
            year = random.randint(2012, 2024)
            mileage = random.randint(20_000, 180_000)
            price = random.randint(4_000, 35_000)
            reg = f"{random.randint(100,999)}-ABC-{random.randint(10,99)}"
            client = random.choice(clients + [None])

            if Vehicle.objects.filter(registration_number=reg).exists():
                continue

            Vehicle.objects.create(
                registration_number=reg,
                make=make,
                model=model,
                year=year,
                mileage_km=mileage,
                price_eur=price,
                status=random.choice(["available", "sold", "maintenance"]),
                client=client,
            )
            created += 1

        self.stdout.write(self.style.SUCCESS(f"Inventaire de démo créé: {created} véhicule(s)."))


