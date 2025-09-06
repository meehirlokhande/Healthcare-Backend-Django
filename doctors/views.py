from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """
    List all doctors or create a new doctor
    """
    permission_classes = [IsAuthenticated]
    queryset = Doctor.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return DoctorListSerializer
        return DoctorSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response({
            'message': 'Doctor created successfully',
            'doctor': serializer.data
        }, status=status.HTTP_201_CREATED)


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update or delete a doctor instance
    """
    permission_classes = [IsAuthenticated]
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Doctor updated successfully',
            'doctor': serializer.data
        }, status=status.HTTP_200_OK)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        
        # Check if doctor has active patient mappings
        active_mappings = instance.patient_mappings.filter(is_active=True).count()
        if active_mappings > 0:
            return Response({
                'error': f'Cannot delete doctor. They have {active_mappings} active patient(s) assigned.'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        self.perform_destroy(instance)
        
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)

