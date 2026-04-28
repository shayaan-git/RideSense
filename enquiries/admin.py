from django.contrib import admin
from .models import Enquiry, Favorite

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('listing', 'user', 'created_at')
    search_fields = ('listing__title', 'user__username')

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('listing', 'user', 'created_at')
