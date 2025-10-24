from rest_framework import serializers
from .models import Billing
from clinic_management.patients.serializers import PatientSerializer
from clinic_management.doctors.serializers import DoctorSerializer

class BillingSerializer(serializers.ModelSerializer):
    """Serializer for Billing model"""
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = Billing
        fields = ['id', 'patient', 'patient_details', 'doctor', 'doctor_details', 
                  'appointment', 'amount', 'discount', 'tax', 'total_amount', 'status', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'total_amount', 'created_at', 'updated_at']

class BillingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a billing record"""
    class Meta:
        model = Billing
        fields = ['patient', 'doctor', 'appointment', 'amount', 'discount', 'tax', 'status']
