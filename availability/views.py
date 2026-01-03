from rest_framework import generics, permissions
from .models import Availability
from .serializers import AvailabilitySerializer

class IsDoctor(permissions.BasePermission):
    """
    Custom permission: only doctors can create/update availability.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'doctor'

# List availability for a specific doctor (or all)
class AvailabilityListView(generics.ListAPIView):
    serializer_class = AvailabilitySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        doctor_id = self.request.query_params.get('doctor')
        if doctor_id:
            return Availability.objects.filter(doctor_id=doctor_id)
        return Availability.objects.all()

class AvailabilityCreateView(generics.CreateAPIView):
    serializer_class = AvailabilitySerializer
    permission_classes = [IsDoctor]

    def perform_create(self, serializer):
        serializer.save(doctor=self.request.user)

class AvailabilityDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AvailabilitySerializer
    permission_classes = [IsDoctor]
    lookup_field = 'id'

    def get_queryset(self):
        return Availability.objects.filter(doctor=self.request.user)
