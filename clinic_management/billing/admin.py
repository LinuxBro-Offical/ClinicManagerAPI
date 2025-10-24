from django.contrib import admin
from .models import Billing

@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'amount', 'total_amount', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['patient__name', 'doctor__name']
    date_hierarchy = 'created_at'
    readonly_fields = ['total_amount']
