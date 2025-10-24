from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'contact_no', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['name', 'contact_no', 'user__username']
    date_hierarchy = 'created_at'
