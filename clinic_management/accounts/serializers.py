from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 
                  'phone', 'gender', 'address', 'date_of_birth', 'created_at']
        read_only_fields = ['id', 'created_at', 'role']

class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration - always creates patient accounts"""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 'last_name',
                  'phone', 'gender', 'address', 'date_of_birth']
        read_only_fields = ['role']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        validated_data['role'] = 'patient'
        user = User.objects.create_user(**validated_data)
        return user

class AdminUserSerializer(serializers.ModelSerializer):
    """Serializer for admin to create/update users with any role"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 
                  'phone', 'gender', 'address', 'date_of_birth', 'created_at']
        read_only_fields = ['id', 'created_at']

class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for password change"""
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
