from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Doctor
from .serializers import DoctorSerializer, DoctorCreateSerializer
from clinic_management.accounts.permissions import IsAdmin

class DoctorViewSet(viewsets.ModelViewSet):
    """ViewSet for Doctor CRUD operations"""
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['specialization']
    search_fields = ['name', 'specialization']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return DoctorCreateSerializer
        return DoctorSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [IsAuthenticated()]
