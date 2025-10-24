from django.contrib import admin
from .models import Prescription

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'medicine_name', 'dosage', 'created_at']
    list_filter = ['created_at', 'doctor']
    search_fields = ['patient__name', 'doctor__name', 'medicine_name']
    date_hierarchy = 'created_at'
