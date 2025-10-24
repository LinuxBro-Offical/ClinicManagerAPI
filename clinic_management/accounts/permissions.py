from rest_framework import permissions

class IsAdmin(permissions.BasePermission):
    """Permission class for Admin role"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'

class IsDoctor(permissions.BasePermission):
    """Permission class for Doctor role"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'doctor'

class IsReceptionist(permissions.BasePermission):
    """Permission class for Receptionist role"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'receptionist'

class IsPatient(permissions.BasePermission):
    """Permission class for Patient role"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'patient'

class IsAdminOrDoctor(permissions.BasePermission):
    """Permission class for Admin or Doctor roles"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in ['admin', 'doctor']

class IsAdminOrReceptionist(permissions.BasePermission):
    """Permission class for Admin or Receptionist roles"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in ['admin', 'receptionist']
