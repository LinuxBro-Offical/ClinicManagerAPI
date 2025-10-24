from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization', 'consultation_fee', 'availability']
    list_filter = ['specialization']
    search_fields = ['name', 'specialization', 'user__username']
