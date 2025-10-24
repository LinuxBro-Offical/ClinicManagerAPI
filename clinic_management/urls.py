"""
URL configuration for clinic_management project.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Clinic Management API",
        default_version='v1',
        description="API documentation for Clinic Management System",
        contact=openapi.Contact(email="contact@clinic.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('clinic_management.accounts.urls')),
    path('api/patients/', include('clinic_management.patients.urls')),
    path('api/doctors/', include('clinic_management.doctors.urls')),
    path('api/appointments/', include('clinic_management.appointments.urls')),
    path('api/prescriptions/', include('clinic_management.prescriptions.urls')),
    path('api/billing/', include('clinic_management.billing.urls')),
    
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
