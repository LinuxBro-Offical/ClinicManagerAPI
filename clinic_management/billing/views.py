from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Billing
from .serializers import BillingSerializer, BillingCreateSerializer
from clinic_management.accounts.permissions import IsAdmin, IsAdminOrReceptionist

class BillingViewSet(viewsets.ModelViewSet):
    """ViewSet for Billing CRUD operations"""
    queryset = Billing.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return BillingCreateSerializer
        return BillingSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.role in ['admin', 'receptionist']:
            return Billing.objects.all()
        elif user.role == 'patient':
            return Billing.objects.filter(patient__user=user)
        return Billing.objects.none()
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminOrReceptionist()]
        return [IsAuthenticated()]
