from rest_framework import serializers
from .models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'doctor', 'availability', 'status', 'created_at']
        read_only_fields = ['patient', 'status', 'created_at']
