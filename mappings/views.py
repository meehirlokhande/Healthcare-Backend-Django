from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import (
    PatientDoctorMappingSerializer,
    PatientDoctorMappingListSerializer,
    PatientMappingsSerializer
)
from patients.models import Patient


class MappingListCreateView(generics.ListCreateAPIView):
    """
    List all patient-doctor mappings or create a new mapping
    """
    permission_classes = [IsAuthenticated]
    queryset = PatientDoctorMapping.objects.filter(is_active=True)
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PatientDoctorMappingListSerializer
        return PatientDoctorMappingSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Verify that the patient belongs to the authenticated user
        patient = serializer.validated_data['patient']
        if patient.created_by != request.user:
            return Response({
                'error': 'You can only assign doctors to your own patients'
            }, status=status.HTTP_403_FORBIDDEN)
        
        self.perform_create(serializer)
        
        return Response({
            'message': 'Patient assigned to doctor successfully',
            'mapping': serializer.data
        }, status=status.HTTP_201_CREATED)


class MappingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update or delete a mapping instance
    """
    permission_classes = [IsAuthenticated]
    serializer_class = PatientDoctorMappingSerializer
    
    def get_object(self):
        mapping_id = self.kwargs.get('pk')
        mapping = get_object_or_404(PatientDoctorMapping, id=mapping_id)
        
        # Ensure user can only access mappings for their own patients
        if mapping.patient.created_by != self.request.user:
            return Response({
                'error': 'You can only access mappings for your own patients'
            }, status=status.HTTP_403_FORBIDDEN)
        
        return mapping
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        
        # Instead of deleting, we deactivate the mapping
        instance.is_active = False
        instance.save()
        
        return Response({
            'message': 'Doctor removed from patient successfully'
        }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def patient_doctors(request, patient_id):
    """
    Get all doctors assigned to a specific patient
    """
    # Verify patient belongs to the authenticated user
    patient = get_object_or_404(Patient, id=patient_id, created_by=request.user)
    
    # Get all active mappings for this patient
    mappings = PatientDoctorMapping.objects.filter(
        patient=patient,
        is_active=True
    ).select_related('doctor')
    
    serializer = PatientMappingsSerializer(mappings, many=True)
    
    return Response({
        'patient': patient.name,
        'doctors': serializer.data
    }, status=status.HTTP_200_OK)

