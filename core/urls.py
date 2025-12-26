from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    # Home
    path("", views.home, name="home"),

    # Auth
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Register
    path("register/patient/", views.register_patient, name="register_patient"),
    path("register/doctor/", views.register_doctor, name="register_doctor"),

    # Dashboards
    path("patient/dashboard/", views.patient_dashboard, name="patient_dashboard"),
    path("doctor/dashboard/", views.doctor_dashboard, name="doctor_dashboard"),

    # Patient appointments
    path("patient/appointments/", views.patient_appointments, name="patient_appointments"),
    path("patient/appointments/create/", views.appointment_create_patient, name="appointment_create_patient"),

    # Patient : doctor list & medical records
    path("patient/doctors/", views.doctor_list, name="doctor_list"),
    path("patient/medical-records/", views.patient_medical_records, name="patient_medical_records"),
    path("patient/medical-records/download/<int:record_id>/",
         views.patient_download_medical_record_pdf, 
         name="patient_download_medical_record_pdf"),

    # Doctor medical records
    path("doctor/medical-records/add/", views.doctor_add_medical_record, name="doctor_add_medical_record"),
    path("doctor/medical-records/edit/<int:record_id>/", views.doctor_edit_medical_record, name="doctor_edit_medical_record"),
    path("doctor/medical-records/delete/<int:record_id>/", views.doctor_delete_medical_record, name="doctor_delete_medical_record"),
    path("doctor/medical-records/download/<int:record_id>/", views.download_medical_record_pdf, name="download_medical_record_pdf"),

    # Doctor appointments
    path("doctor/appointments/", views.doctor_appointments, name="doctor_appointments"),
    path("doctor/appointments/<int:pk>/confirm/", views.doctor_appointment_confirm, name="doctor_appointment_confirm"),
    path("doctor/appointments/<int:pk>/cancel/", views.doctor_appointment_cancel, name="doctor_appointment_cancel"),
]
