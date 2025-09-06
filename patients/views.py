from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Patient
from .serializers import PatientSerializer, PatientListSerializer


class PatientListCreateView(generics.ListCreateAPIView):
    """
    List all patients created by the authenticated user or create a new patient
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PatientListSerializer
        return PatientSerializer
    
    def get_queryset(self):
        # Return only patients created by the authenticated user
        return Patient.objects.filter(created_by=self.request.user)
    
    def perform_create(self, serializer):
        # Automatically set the current user as the creator
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'message': 'Patient created successfully',
            'patient': serializer.data
        }, status=status.HTTP_201_CREATED)


class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update or delete a patient instance
    """
    permission_classes = [IsAuthenticated]
    serializer_class = PatientSerializer
    
    def get_object(self):
        # Ensure user can only access their own patients
        patient_id = self.kwargs.get('pk')
        return get_object_or_404(
            Patient,
            id=patient_id,
            created_by=self.request.user
        )
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Patient updated successfully',
            'patient': serializer.data
        }, status=status.HTTP_200_OK)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        
        return Response({
            'message': 'Patient deleted successfully'
        }, status=status.HTTP_200_OK)

