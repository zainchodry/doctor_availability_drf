from django.urls import path
from .views import (
    AppointmentCreateView,
    AppointmentPatientListView,
    AppointmentDoctorListView,
    AppointmentStatusUpdateView,
    AppointmentAdminListView,
)

urlpatterns = [
    path('create/', AppointmentCreateView.as_view(), name='appointment-create'),
    path('my/', AppointmentPatientListView.as_view(), name='appointment-my'),
    path('doctor/', AppointmentDoctorListView.as_view(), name='appointment-doctor'),
    path('doctor/<int:id>/status/', AppointmentStatusUpdateView.as_view(), name='appointment-status'),
    path('admin/', AppointmentAdminListView.as_view(), name='appointment-admin'),
]
