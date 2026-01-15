from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Appointment
from doctors.models import Doctor
from users.models import Patient
from .forms import AppointmentForm

# Create your views here.


def book_appointment( request , doctor_id):
    doctor = get_object_or_404(Doctor , id = doctor_id , availability = True)
    #patient = get_object_or_404(Patient , user = request.user)

    if request.user.role != 'patient':
        messages.success(request , "Only patients can book appointments!")
        return redirect('doctor_dashboard')
    

    try:
        patient = Patient.objects.get(user=request.user)

    except Patient.DoesNotExist:
        patient = Patient.objects.create(
            user=request.user,
            date_of_birth=None,
            blood_group='',
            allergies='',
        )
        messages.info(request, "Basic patient profile created. Please complete it later.")
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit = False)
            appointment.patient = patient
            appointment.doctor = doctor
            appointment.save()
            messages.success(request , "Appointment has been requested!")
            return redirect('my_appointments')
    else:
        form = AppointmentForm()

    return render(request , 'appointments/book.html' , {
        'form' : form,
        'doctor' : doctor,
    })
    
@login_required
def my_appointments(request):
    
    if request.user.role == 'patient':
        patient = get_object_or_404(Patient , user = request.user)
        appointments = Appointment.objects.filter(patient = patient)
        template = 'appointments/patient_appointments.html'
    
    else:
        doctor = get_object_or_404(Doctor , user = request.user)
        appointments = Appointment.objects.filter(doctor = doctor)
        template = 'appointments/doctor_appointments.html'

    status_filter = request.GET.get('status')
    if status_filter:
        appointments = appointments.filter(status = status_filter)

    return render(request , template , {
        'appointments' : appointments,
        'status_choices' : Appointment.STATUS_CHOICES,
    })


@login_required
def appointment_detail(request , appointment_id):
    appointment = get_object_or_404(Appointment , id = appointment_id)

    if request.user.role == 'patient' and appointment.patient.user != request.user:
        messages.success(request , "Unauthorized Access!!")
        return redirect('patient_dashboard')
    elif request.user.role == 'doctor' and appointment.doctor != request.user:
        messages.success(request , "Unauthorized Access!!")
        return redirect('patient_dashboard')

    return render(request , 'appointments/detail.html' , {
        'appointment' : appointment,
    })


@login_required
def update_appointment_status(request , appointment_id , status):
    appointment = get_object_or_404(Appointment , id = appointment_id)

    is_authorized = False

    if request.user.role == 'patient':
        patient = get_object_or_404(Patient , user = request.user)
        if appointment.patient == patient and status == 'cancelled':
            is_authorized = True

    elif request.user.role == 'doctor':
        doctor = get_object_or_404(Doctor , user = request.user)
        if appointment.doctor == doctor:
            is_authorized = True
    
    if not is_authorized:
        messages.error(request , 'Unauthorized access')
        if request.user.role == 'patient':
            return redirect('patient_dashboard')
        else:
            return redirect('doctor_dashboard')
    
    if status in [choice[0] for choice in Appointment.STATUS_CHOICES]:
        appointment.status = status
        appointment.save()
        messages.success(request , f"Appointment updated to {status}!")

    return redirect('appointment_detail' , appointment_id = appointment.id)

@login_required
def cancel_appointment(request , appointment_id):
    appointment = get_object_or_404(Appointment , id = appointment_id)

    if request.user.role != 'patient' or request.user.role != 'doctor':
        messages.success(request , "Unauthorized Access!!")
        if request.user.role == 'patient':
            return redirect('patient_dashboard')
        elif request.user.role == 'doctor':
            return redirect('doctor_dashboard')
        
    if request.method == 'POST':
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request , "Appointment successfully Cancelled!")
        return redirect('my_appointments')
    
    return render(request , 'appointments/cancelled' , {
        'appointment' : appointment,
    })