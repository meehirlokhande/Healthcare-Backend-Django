from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for Doctor model"""
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone', 'address',
            'specialization', 'experience_years', 'qualifications',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_email(self, value):
        """Validate email format and uniqueness"""
        if not value:
            raise serializers.ValidationError("Email is required.")
        
        # Check for uniqueness during updates
        if self.instance and self.instance.email != value:
            if Doctor.objects.filter(email=value).exists():
                raise serializers.ValidationError("A doctor with this email already exists.")
        elif not self.instance:
            # For new doctors
            if Doctor.objects.filter(email=value).exists():
                raise serializers.ValidationError("A doctor with this email already exists.")
        
        return value
    
    def validate_phone(self, value):
        """Validate phone number format"""
        if not value:
            raise serializers.ValidationError("Phone number is required.")
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError("Enter a valid phone number.")
        return value
    
    def validate_experience_years(self, value):
        """Validate experience years"""
        if value < 0:
            raise serializers.ValidationError("Experience years cannot be negative.")
        if value > 60:
            raise serializers.ValidationError("Experience years seems unrealistic.")
        return value


class DoctorListSerializer(serializers.ModelSerializer):
    """Simplified serializer for doctor list view"""
    
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'email', 'phone', 'specialization', 'experience_years']

