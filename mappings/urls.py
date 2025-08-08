from django.urls import path
from .views import PatientDoctorMappingListCreateView, PatientDoctorMappingDetailView, PatientDoctorMappingByPatientView

urlpatterns = [
    path('', PatientDoctorMappingListCreateView.as_view(), name='mapping-list-create'),
    path('<int:pk>/', PatientDoctorMappingDetailView.as_view(), name='mapping-detail'),
    path('<int:patient_id>/', PatientDoctorMappingByPatientView.as_view(), name='mapping-by-patient'),
]