# users/admin.py
from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    # Just show these fields in the list view
    list_display = ['username', 'email', 'role', 'is_active']

    # Add search box
    search_fields = ['username', 'email']
    
    # Add filter by role
    list_filter = ['role']