from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import LoginForm, PatientRegisterForm, DoctorRegisterForm
from .models import Patient, Doctor, Appointment, MedicalRecord
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import AppointmentForm
from .models import Appointment, Doctor, Patient
from .forms import MedicalRecordForm
from reportlab.pdfgen import canvas
from django.http import HttpResponse



# ------------------------------
#     LOGIN
# ------------------------------

def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password"]
        )

        if user:
            login(request, user)

            # redirection selon rôle
            if hasattr(user, "doctor_profile"):
                return redirect("core:doctor_dashboard")
            else:
                return redirect("core:patient_dashboard")

    return render(request, "auth/login.html", {"form": form})


# ------------------------------
#     LOGOUT
# ------------------------------

def logout_view(request):
    logout(request)
    return redirect("core:login")


# ------------------------------
#     REGISTER PATIENT
# ------------------------------


def register_patient(request):
    form = PatientRegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        # Création du profil patient
        Patient.objects.create(
            user=user,
            phone=form.cleaned_data["phone"],
            address=form.cleaned_data["address"]
        )
        # Connexion automatique après inscription
        login(request, user)
        return redirect("core:patient_dashboard")

    return render(request, "auth/register_patient.html", {"form": form})

# ------------------------------
#     REGISTER DOCTOR
# ------------------------------

def register_doctor(request):
    form = DoctorRegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        Doctor.objects.create(
            user=user,
            speciality=form.cleaned_data["speciality"],
            cabinet=form.cleaned_data["cabinet"],
            horaires=form.cleaned_data["horaires"],
        )
        return redirect("core:login")

    return render(request, "auth/register_doctor.html", {"form": form})


# ------------------------------
#     PATIENT DASHBOARD
# ------------------------------

@login_required
def patient_dashboard(request):
    patient = request.user.patient_profile
    appointments = Appointment.objects.filter(patient=patient)
    records = MedicalRecord.objects.filter(patient=patient)

    return render(request, "patient/dashboard.html", {
        "appointments": appointments,
        "records": records,
    })


# ------------------------------
#     DOCTOR DASHBOARD
# ------------------------------

@login_required
def doctor_dashboard(request):
    doctor = request.user.doctor_profile
    
    appointments = Appointment.objects.filter(doctor=doctor)
    patients = Patient.objects.all()
    records = MedicalRecord.objects.filter(doctor=doctor).order_by('-date')  # 🔥 ajout

    return render(request, "doctor/dashboard.html", {
        "appointments": appointments,
        "patients": patients,
        "records": records,  # 🔥 ajout
    })


def is_doctor(user):
    return hasattr(user, "doctor_profile")

def is_patient(user):
    return hasattr(user, "patient_profile")


# --- Patient : créer RDV
@login_required
@user_passes_test(is_patient)
def appointment_create_patient(request):
    patient = request.user.patient_profile
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.patient = patient
            appt.status = "pending"
            appt.save()
            messages.success(request, "Rendez-vous demandé — le médecin doit confirmer.")
            return redirect("core:patient_appointments")
    else:
        form = AppointmentForm()
    return render(request, "patient/appointment_form.html", {"form": form})


# --- Patient : lister ses RDV
@login_required
@user_passes_test(is_patient)
def patient_appointments(request):
    patient = request.user.patient_profile
    appointments = Appointment.objects.filter(patient=patient).order_by("-date_time")
    return render(request, "patient/appointments.html", {"appointments": appointments})


# --- Docteur : lister RDV à gérer
@login_required
@user_passes_test(is_doctor)
def doctor_appointments(request):
    doctor = request.user.doctor_profile
    appointments = Appointment.objects.filter(doctor=doctor).order_by("date_time")
    return render(request, "doctor/appointments.html", {"appointments": appointments})


# --- Docteur : confirmer RDV
@login_required
@user_passes_test(is_doctor)
def doctor_appointment_confirm(request, pk):
    appt = get_object_or_404(Appointment, pk=pk, doctor=request.user.doctor_profile)
    appt.status = "confirmed"
    appt.save()
    messages.success(request, f"Rendez-vous confirmé ({appt.patient.user.get_full_name()}).")
    return redirect("core:doctor_appointments")


# --- Docteur : annuler RDV
@login_required
@user_passes_test(is_doctor)
def doctor_appointment_cancel(request, pk):
    appt = get_object_or_404(Appointment, pk=pk, doctor=request.user.doctor_profile)
    appt.status = "cancelled"
    appt.save()
    messages.warning(request, f"Rendez-vous annulé ({appt.patient.user.get_full_name()}).")
    return redirect("core:doctor_appointments")

def home(request):
    return render(request, "home.html")

@login_required
@user_passes_test(is_patient)
def doctor_list(request):
    doctors = Doctor.objects.all()
    
    # Récupérer le paramètre de recherche
    speciality = request.GET.get('speciality', '')
    
    # Filtrer par spécialité si un terme est fourni
    if speciality:
        doctors = doctors.filter(speciality__icontains=speciality)
    
    return render(request, "patient/doctor_list.html", {"doctors": doctors})

# Dossiers médicaux du patient
@login_required
@user_passes_test(is_patient)
def patient_medical_records(request):
    patient = request.user.patient_profile
    records = MedicalRecord.objects.filter(patient=patient)
    return render(request, "patient/medical_records.html", {"records": records})


@login_required
@user_passes_test(is_doctor)
def doctor_add_medical_record(request):
    doctor = request.user.doctor_profile

    if request.method == "POST":
        form = MedicalRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.doctor = doctor  # associer le dossier au médecin connecté
            record.save()
            messages.success(request, "Dossier médical ajouté avec succès.")
            return redirect("core:doctor_dashboard")
    else:
        form = MedicalRecordForm()

    return render(request, "doctor/add_medical_record.html", {
        "form": form
    })
@login_required
@user_passes_test(is_doctor)
def doctor_edit_medical_record(request, record_id):
    doctor = request.user.doctor_profile
    record = get_object_or_404(MedicalRecord, id=record_id, doctor=doctor)

    if request.method == "POST":
        form = MedicalRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, "Dossier médical modifié avec succès.")
            return redirect("core:doctor_dashboard")
    else:
        form = MedicalRecordForm(instance=record)

    return render(request, "doctor/edit_medical_record.html", {
        "form": form,
        "record": record
    })
@login_required
@user_passes_test(is_doctor)
def doctor_delete_medical_record(request, record_id):
    doctor = request.user.doctor_profile
    record = get_object_or_404(MedicalRecord, id=record_id, doctor=doctor)

    if request.method == "POST":
        record.delete()
        messages.success(request, "Dossier médical supprimé.")
        return redirect("core:doctor_dashboard")

    return render(request, "doctor/delete_confirmation.html", {
        "record": record
    })
from reportlab.pdfgen import canvas
from django.http import HttpResponse

@login_required
@user_passes_test(is_doctor)
def download_medical_record_pdf(request, record_id):
    doctor = request.user.doctor_profile
    record = get_object_or_404(MedicalRecord, id=record_id, doctor=doctor)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="dossier_{record.id}.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica", 14)

    p.drawString(100, 800, "Dossier Médical")
    p.drawString(100, 770, f"Patient : {record.patient.user.first_name} {record.patient.user.last_name}")
    p.drawString(100, 750, f"Médecin : {record.doctor.user.first_name} {record.doctor.user.last_name}")
    p.drawString(100, 730, f"Date : {record.date}")

    p.drawString(100, 700, "Description :")
    text_object = p.beginText(100, 680)
    text_object.setFont("Helvetica", 12)
    text_object.textLines(record.description)

    p.drawText(text_object)
    p.showPage()
    p.save()

    return response

@login_required
@user_passes_test(is_doctor)
def doctor_patient_history(request, patient_id):
    doctor = request.user.doctor_profile
    patient = get_object_or_404(Patient, id=patient_id)

    records = MedicalRecord.objects.filter(patient=patient, doctor=doctor).order_by("-date")

    return render(request, "doctor/patient_history.html", {
        "patient": patient,
        "records": records
    })
@login_required
@user_passes_test(is_patient)
def patient_download_medical_record_pdf(request, record_id):
    patient = request.user.patient_profile
    record = get_object_or_404(MedicalRecord, id=record_id, patient=patient)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="dossier_{record.id}.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica", 14)
    p.drawString(100, 800, "Dossier Médical")
    p.drawString(100, 770, f"Patient : {record.patient.user.get_full_name}")
    p.drawString(100, 750, f"Médecin : {record.doctor.user.get_full_name}")
    p.drawString(100, 730, f"Date : {record.date}")
    p.drawString(100, 700, "Description :")
    text_object = p.beginText(100, 680)
    text_object.setFont("Helvetica", 12)
    text_object.textLines(record.description)
    p.drawText(text_object)
    p.showPage()
    p.save()

    return response
