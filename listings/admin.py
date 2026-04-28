from django.contrib import admin
from .models import Listing

@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'model', 'price', 'location', 'seller', 'status', 'created_at')
    list_filter = ('brand', 'fuel_type', 'transmission', 'status')
    search_fields = ('title', 'brand', 'model', 'location')
    list_editable = ('status',)
