from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from listings.models import Listing

User = get_user_model()

LISTINGS = [
    {
        "title": "2019 Maruti Swift VXI - Single Owner",
        "brand": "Maruti", "model": "Swift", "year": 2019, "mileage": 42000,
        "fuel_type": "Petrol", "transmission": "Manual",
        "price": 595000, "location": "Mumbai",
        "description": "Excellent condition, well maintained. Full service history available. New tyres fitted. Insurance valid till 2025.",
        "image_url": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=800&q=80",
    },
    {
        "title": "2021 Hyundai Creta SX+ Turbo",
        "brand": "Hyundai", "model": "Creta", "year": 2021, "mileage": 28000,
        "fuel_type": "Petrol", "transmission": "Automatic",
        "price": 1250000, "location": "Delhi",
        "description": "Top variant with sunroof. Blaupunkt sound system, ventilated seats. No accidents.",
        "image_url": "https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7?w=800&q=80",
    },
    {
        "title": "2020 Tata Nexon EV Prime",
        "brand": "Tata", "model": "Nexon EV", "year": 2020, "mileage": 18000,
        "fuel_type": "Electric", "transmission": "Automatic",
        "price": 1080000, "location": "Pune",
        "description": "Zero emissions, 312km range. Fast charging cable included. Battery warranty valid.",
        "image_url": "https://images.unsplash.com/photo-1593941707882-a5bba14938c7?w=800&q=80",
    },
    {
        "title": "2018 Honda City ZX CVT",
        "brand": "Honda", "model": "City", "year": 2018, "mileage": 55000,
        "fuel_type": "Petrol", "transmission": "Automatic",
        "price": 780000, "location": "Bangalore",
        "description": "Top-of-the-line City with Honda Sensing. Lane assist, adaptive cruise control.",
        "image_url": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=800&q=80",
    },
    {
        "title": "2017 Toyota Innova Crysta 2.4G MT",
        "brand": "Toyota", "model": "Innova Crysta", "year": 2017, "mileage": 85000,
        "fuel_type": "Diesel", "transmission": "Manual",
        "price": 1450000, "location": "Chennai",
        "description": "7-seater family vehicle in excellent condition. Used for family trips, very well maintained.",
        "image_url": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=800&q=80",
    },
    {
        "title": "2022 Kia Seltos HTX+ DCT",
        "brand": "Kia", "model": "Seltos", "year": 2022, "mileage": 12000,
        "fuel_type": "Petrol", "transmission": "Automatic",
        "price": 1550000, "location": "Hyderabad",
        "description": "Almost new. Panoramic sunroof, Bose audio, 360-degree camera. Under warranty.",
        "image_url": "https://images.unsplash.com/photo-1580274455191-1c62238fa333?w=800&q=80",
    },
    {
        "title": "2016 Ford EcoSport Titanium+",
        "brand": "Ford", "model": "EcoSport", "year": 2016, "mileage": 70000,
        "fuel_type": "Diesel", "transmission": "Manual",
        "price": 620000, "location": "Ahmedabad",
        "description": "Well maintained diesel. Good fuel efficiency. Recent service done.",
        "image_url": "https://images.unsplash.com/photo-1542362567-b07e54358753?w=800&q=80",
    },
    {
        "title": "2023 MG Hector Plus Sharp",
        "brand": "MG", "model": "Hector Plus", "year": 2023, "mileage": 8000,
        "fuel_type": "Petrol", "transmission": "Manual",
        "price": 2100000, "location": "Kolkata",
        "description": "Latest model. Connected car features, massive 14-inch screen, 6-seater luxury.",
        "image_url": "https://images.unsplash.com/photo-1555215695-3004980ad54e?w=800&q=80",
    },
]

class Command(BaseCommand):
    help = 'Seed the database with sample listings'

    def handle(self, *args, **options):
        seller, created = User.objects.get_or_create(
            username='demo_seller',
            defaults={
                'email': 'seller@ridesense.com',
                'role': 'seller',
                'first_name': 'Demo',
                'last_name': 'Seller',
            }
        )
        if created:
            seller.set_password('demo1234')
            seller.save()
            self.stdout.write(f'Created seller: demo_seller / demo1234')

        buyer, created = User.objects.get_or_create(
            username='demo_buyer',
            defaults={
                'email': 'buyer@ridesense.com',
                'role': 'buyer',
                'first_name': 'Demo',
                'last_name': 'Buyer',
            }
        )
        if created:
            buyer.set_password('demo1234')
            buyer.save()
            self.stdout.write(f'Created buyer: demo_buyer / demo1234')

        if not Listing.objects.exists():
            for data in LISTINGS:
                Listing.objects.create(seller=seller, **data)
            self.stdout.write(self.style.SUCCESS(f'✅ Created {len(LISTINGS)} demo listings!'))
        else:
            self.stdout.write('Listings already exist. Skipping seed.')

        self.stdout.write(self.style.SUCCESS('\n RideSense is ready! Run: python manage.py runserver'))
