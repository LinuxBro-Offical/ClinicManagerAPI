from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Prescription
from .serializers import PrescriptionSerializer, PrescriptionCreateSerializer
from clinic_management.accounts.permissions import IsDoctor

class PrescriptionViewSet(viewsets.ModelViewSet):
    """ViewSet for Prescription CRUD operations"""
    queryset = Prescription.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return PrescriptionCreateSerializer
        return PrescriptionSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Prescription.objects.all()
        elif user.role == 'doctor':
            return Prescription.objects.filter(doctor__user=user)
        elif user.role == 'patient':
            return Prescription.objects.filter(patient__user=user)
        return Prescription.objects.none()
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsDoctor()]
        return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        if self.request.user.role == 'doctor':
            doctor = self.request.user.doctor_profile
            serializer.save(doctor=doctor)
        else:
            serializer.save()
