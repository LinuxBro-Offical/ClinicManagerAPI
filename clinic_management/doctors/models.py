from django.db import models
from django.conf import settings

class Doctor(models.Model):
    """Doctor profile model linked to User with role=Doctor"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor_profile')
    name = models.CharField(max_length=200)
    specialization = models.CharField(max_length=100)
    qualifications = models.TextField()
    contact_info = models.CharField(max_length=15)
    availability = models.CharField(max_length=200, help_text="e.g., Mon-Fri 9AM-5PM")
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"
