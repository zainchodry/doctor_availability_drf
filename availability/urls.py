from django.urls import path
from .views import AvailabilityListView, AvailabilityCreateView, AvailabilityDetailView

urlpatterns = [
    path('', AvailabilityListView.as_view(), name='availability-list'),
    path('create/', AvailabilityCreateView.as_view(), name='availability-create'),
    path('<int:id>/', AvailabilityDetailView.as_view(), name='availability-detail'),
]
