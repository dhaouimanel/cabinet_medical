from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Patient, Doctor

from .models import Appointment, Doctor
from .models import MedicalRecord

class AppointmentForm(forms.ModelForm):
    date_time = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local", "class":"form-control"})
    )

    class Meta:
        model = Appointment
        fields = ["doctor", "date_time", "notes"]
        widgets = {
            "doctor": forms.Select(attrs={"class":"form-select"}),
            "notes": forms.Textarea(attrs={"class":"form-control", "rows":3}),
        }
# ------------------------------
#     LOGIN
# ------------------------------

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


# ------------------------------
#     REGISTER PATIENT
# ------------------------------

class PatientRegisterForm(UserCreationForm):
    phone = forms.CharField()
    address = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]


# ------------------------------
#     REGISTER DOCTOR
# ------------------------------

class DoctorRegisterForm(UserCreationForm):
    speciality = forms.CharField()
    cabinet = forms.CharField()
    horaires = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model = MedicalRecord
        fields = ["patient", "description", "date"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }