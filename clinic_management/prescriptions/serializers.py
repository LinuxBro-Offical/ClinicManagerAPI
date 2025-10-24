from rest_framework import serializers
from .models import Prescription
from clinic_management.patients.serializers import PatientSerializer
from clinic_management.doctors.serializers import DoctorSerializer

class PrescriptionSerializer(serializers.ModelSerializer):
    """Serializer for Prescription model"""
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = Prescription
        fields = ['id', 'patient', 'patient_details', 'doctor', 'doctor_details', 
                  'appointment', 'medicine_name', 'dosage', 'frequency', 'duration', 
                  'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class PrescriptionCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a prescription"""
    class Meta:
        model = Prescription
        fields = ['patient', 'doctor', 'appointment', 'medicine_name', 'dosage', 
                  'frequency', 'duration', 'notes']
