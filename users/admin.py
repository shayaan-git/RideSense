from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Extra', {'fields': ('phone', 'role')}),
    )
    list_display = ('username', 'email', 'role', 'phone', 'is_staff')

admin.site.register(User, UserAdmin)
