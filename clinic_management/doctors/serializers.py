from rest_framework import serializers
from .models import Doctor
from clinic_management.accounts.serializers import UserSerializer

class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor model"""
    user_details = UserSerializer(source='user', read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'user_details', 'name', 'specialization', 'qualifications', 
                  'contact_info', 'availability', 'consultation_fee', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class DoctorCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a doctor"""
    class Meta:
        model = Doctor
        fields = ['user', 'name', 'specialization', 'qualifications', 
                  'contact_info', 'availability', 'consultation_fee']
