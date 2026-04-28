from django.db import models
from django.conf import settings
from django.urls import reverse

class Listing(models.Model):
    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Electric', 'Electric'),
        ('CNG', 'CNG'),
        ('Hybrid', 'Hybrid'),
    ]
    TRANSMISSION_CHOICES = [
        ('Manual', 'Manual'),
        ('Automatic', 'Automatic'),
    ]
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('inactive', 'Inactive'),
    ]

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='listings'
    )
    title = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    mileage = models.IntegerField(help_text='Mileage in km')
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='Petrol')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default='Manual')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True, max_length=500, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('listing_detail', kwargs={'pk': self.pk})

    @property
    def formatted_price(self):
        p = int(self.price)
        s = str(p)
        if len(s) > 3:
            last3 = s[-3:]
            rest = s[:-3]
            groups = []
            while len(rest) > 2:
                groups.insert(0, rest[-2:])
                rest = rest[:-2]
            if rest:
                groups.insert(0, rest)
            return '\u20b9' + ','.join(groups) + ',' + last3
        return '\u20b9' + s

    @property
    def fuel_badge_class(self):
        colors = {
            'Petrol': 'badge-petrol',
            'Diesel': 'badge-diesel',
            'Electric': 'badge-electric',
            'CNG': 'badge-cng',
            'Hybrid': 'badge-hybrid',
        }
        return colors.get(self.fuel_type, 'badge-secondary')

    @property
    def placeholder_image(self):
        return f'https://picsum.photos/seed/car{self.pk}/800/450'
