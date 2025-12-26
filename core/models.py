from django.db import models
from django.contrib.auth.models import User

# ------------------------------
#     ROLES UTILISATEURS
# ------------------------------

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="patient_profile")
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Patient : {self.user.get_full_name()}"


class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="doctor_profile")
    speciality = models.CharField(max_length=150)
    cabinet = models.CharField(max_length=255)
    horaires = models.TextField()

    def __str__(self):
        return f"Dr. {self.user.get_full_name()} ({self.speciality})"


# ------------------------------
#     RENDEZ-VOUS
# ------------------------------

# core/models.py (fragment)
APPOINTMENT_STATUS = [
    ("pending", "En attente"),
    ("confirmed", "Confirmé"),
    ("cancelled", "Annulé"),
    ("done", "Effectué"),
]

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=APPOINTMENT_STATUS, default="pending")
    notes = models.TextField(blank=True)



# ------------------------------
#     DOSSIERS MÉDICAUX
# ------------------------------

class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True)
    description = models.TextField()
    date = models.DateField()

    def __str__(self):
        return f"Dossier de {self.patient.user.first_name} ({self.date})"
