# doctors/admin.py
from django.contrib import admin
from .models import Specialization, Doctor

# Simple registration
admin.site.register(Specialization)
admin.site.register(Doctor)