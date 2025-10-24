from rest_framework import serializers
from .models import Appointment
from clinic_management.patients.serializers import PatientSerializer
from clinic_management.doctors.serializers import DoctorSerializer

class AppointmentSerializer(serializers.ModelSerializer):
    """Serializer for Appointment model"""
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'patient_details', 'doctor', 'doctor_details',
                  'appointment_date', 'appointment_time', 'reason', 'status', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate(self, attrs):
        if self.instance is None:
            conflicting = Appointment.objects.filter(
                doctor=attrs.get('doctor'),
                appointment_date=attrs.get('appointment_date'),
                appointment_time=attrs.get('appointment_time'),
                status='scheduled'
            )
        else:
            conflicting = Appointment.objects.filter(
                doctor=attrs.get('doctor', self.instance.doctor),
                appointment_date=attrs.get('appointment_date', self.instance.appointment_date),
                appointment_time=attrs.get('appointment_time', self.instance.appointment_time),
                status='scheduled'
            ).exclude(pk=self.instance.pk)
        
        if conflicting.exists():
            raise serializers.ValidationError("This time slot is already booked for this doctor.")
        
        return attrs

class AppointmentCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating an appointment"""
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'reason', 'status']
