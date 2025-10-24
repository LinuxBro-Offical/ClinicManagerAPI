from rest_framework import serializers
from .models import Patient
from clinic_management.accounts.serializers import UserSerializer

class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model"""
    user_details = UserSerializer(source='user', read_only=True)
    
    class Meta:
        model = Patient
        fields = ['id', 'user', 'user_details', 'name', 'age', 'gender', 'contact_no', 
                  'address', 'medical_history', 'allergies', 'emergency_contact', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class PatientCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a patient"""
    class Meta:
        model = Patient
        fields = ['user', 'name', 'age', 'gender', 'contact_no', 
                  'address', 'medical_history', 'allergies', 'emergency_contact']
