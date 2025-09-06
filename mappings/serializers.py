from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.models import Patient
from doctors.models import Doctor
from patients.serializers import PatientListSerializer
from doctors.serializers import DoctorListSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    """Serializer for PatientDoctorMapping model"""
    
    patient_details = PatientListSerializer(source='patient', read_only=True)
    doctor_details = DoctorListSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_details', 'doctor_details',
            'notes', 'is_active', 'assigned_at'
        ]
        read_only_fields = ['id', 'assigned_at', 'patient_details', 'doctor_details']
    
    def validate(self, attrs):
        """Validate that patient and doctor exist and mapping doesn't already exist"""
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        
        if not patient:
            raise serializers.ValidationError({"patient": "Patient is required."})
        if not doctor:
            raise serializers.ValidationError({"doctor": "Doctor is required."})
        
        # Check if mapping already exists (for creation)
        if not self.instance:
            existing_mapping = PatientDoctorMapping.objects.filter(
                patient=patient,
                doctor=doctor,
                is_active=True
            ).exists()
            
            if existing_mapping:
                raise serializers.ValidationError("This patient is already assigned to this doctor.")
        
        return attrs


class PatientDoctorMappingListSerializer(serializers.ModelSerializer):
    """Simplified serializer for mapping list view"""
    
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient_name', 'doctor_name', 'doctor_specialization',
            'is_active', 'assigned_at'
        ]


class PatientMappingsSerializer(serializers.ModelSerializer):
    """Serializer to show all doctors assigned to a specific patient"""
    
    doctors = DoctorListSerializer(source='doctor', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'doctors', 'notes', 'is_active', 'assigned_at']

