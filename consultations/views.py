from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apppointments.models import Appointment
from .models import Consultation
import uuid
import re

# Create your views here.


def start_consultation(request , appointment_id):
    appointment = get_object_or_404(Appointment , id = appointment_id)

    if request.user.role == 'doctor'  and appointment.doctor.user != request.user:
        messages.error(request , "You can consult your own appointments only!!")
        return redirect('doctor_dashboard')
    
    if request.user.role == 'patient'  and appointment.patient.user != request.user:
        messages.error(request , "You can join your own appointments only!!")
        return redirect('patient_dashboard')
    
    consultation , created = Consultation.objects.get_or_create(
        appointment = appointment ,
        defaults = {
            'room_name' : f"consultation-{appointment.id}-{uuid.uuid4().hex[:8]}",
            'status' : 'confirmed',
        }
    )

    if created:
        messages.success(request , "Consultation room Created!!")

    if request.user.role == 'doctor':
        consultation.start_call()

    return render(request , 'consultations/video_call.html' , {
        'appointment' : appointment ,
        'consultation' : consultation,
        'is_doctor' : request.user.role == 'doctor',
        'other_user' : appointment.patient.user
          if request.user.role == 'doctor'
          else appointment.doctor.user,
        'current_user' : request.user,
    })


@login_required
def join_consultation(request , appointment_id):
    appointment = get_object_or_404(Appointment , id = appointment_id)

    if request.user.role == 'patient' and appointment.patient.user != request.user:
        messages.error(request , "You can only join your own appoitment!")
        return redirect('patient_dashboard')
    
    if request.user.role == 'doctor' and appointment.doctor.user != request.user:
        messages.error(request , "You can only join your own appoitment!")
        return redirect('doctor_dashboard')
    
    consultation = get_object_or_404(Consultation , appointment = appointment)

    if consultation.status == 'ended':
        messages.error(request , "Your meeting has ended...")
        return redirect('appointment_detail' , appointment_id = appointment.id)
    
    return render(request , 'consultations/video_call.html' , {
        'appointment' : appointment,
        'consultation' : consultation,
        'is_doctor': request.user.role == 'doctor',
        'other_user': appointment.patient.user
          if request.user.role == 'doctor'
          else appointment.doctor.user,
        'current_user': request.user
    })


@login_required
def end_consultation(request , appointment_id):
    appointment = get_object_or_404(Appointment , id = appointment_id)
    consultation = get_object_or_404(Consultation , appointment = appointment)

    consultation.end_call()
    messages.success(request , "You ended this meeting!")

    if appointment.status == 'confirmed':
        appointment.status = 'completed'
        appointment.save()

    return redirect('appointment_detail' , appointment_id = appointment.id)