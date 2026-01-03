from rest_framework import generics, permissions
from .models import Appointment
from .serializers import AppointmentSerializer
from .permissions import IsPatient, IsDoctor, IsAdmin
from rest_framework.response import Response
from rest_framework import status

class AppointmentCreateView(generics.CreateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def perform_create(self, serializer):
        serializer.save(patient=self.request.user, status='Pending')

class AppointmentPatientListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsPatient]

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.request.user)

class AppointmentDoctorListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsDoctor]

    def get_queryset(self):
        return Appointment.objects.filter(doctor=self.request.user)

class AppointmentStatusUpdateView(generics.UpdateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsDoctor]
    lookup_field = 'id'

    def get_queryset(self):
        return Appointment.objects.filter(doctor=self.request.user)

    def update(self, request, *args, **kwargs):
        appointment = self.get_object()
        status_value = request.data.get('status')
        if status_value not in ['Approved', 'Rejected']:
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        appointment.status = status_value
        appointment.save()
        serializer = self.get_serializer(appointment)
        return Response(serializer.data)

class AppointmentAdminListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAdmin]
    queryset = Appointment.objects.all()
