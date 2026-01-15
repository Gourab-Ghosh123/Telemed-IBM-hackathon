from datetime import date, timedelta
from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth import login , authenticate , logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apppointments.models import Appointment
from doctors.models import Doctor
from .models import User , Patient
from .forms import PatientSignupForm , DoctorSignupForm , LoginForm

# Create your views here.

def home(request):
    return render(request , 'users/home.html')

def patient_signup(request):
    if request.user.is_authenticated:
        return redirect('patient_dashboard')
    
    if request.method == 'POST':
        form = PatientSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request , user)
            messages.success(request , 'Patient account has been created!')
            return redirect('patient_dashboard')
        
    else:
        form = PatientSignupForm()
        
    return render(request , 'users/patient_signup.html' , {'form' : form})
    

def doctor_signup(request):
    if request.user.is_authenticated:
        return redirect('doctor_dashboard')
    
    if request.method == 'POST':
        form = DoctorSignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            print(f"DEBUG: User created with role = {user.role}")
            login(request, user)
            print(f"DEBUG: After login, role = {user.role}")
            messages.success(request, 'Doctor account has been created!')
            return redirect('doctor_dashboard')
    else:
        form = DoctorSignupForm()

    return render(request, 'users/doctor_signup.html', {'form': form})
    

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username = username , password = password)

            if user:
                login(request , user)
                messages.success(request , f"Welcome Back , {user.username}!")

                if user.role == 'patient':
                    return redirect('patient_dashboard')
                else:
                    return redirect('doctor_dashboard')
            
    else:
        form = LoginForm()

    return render(request , 'users/login.html' , {'form' : form})
    

@login_required
def user_logout(request):
    logout(request)
    messages.success(request , 'Logged out successfully!')
    return redirect('home')
    

@login_required
def patient_dashboard(request):

    if request.user.role != 'patient':
        return redirect('doctor_dashboard')
    
    try:
        patient_profile = Patient.objects.get(user = request.user)
        has_profile = True

        all_appointments = Appointment.objects.filter(patient = patient_profile)
        total_appointments = all_appointments.count()
        completed_appointments = all_appointments.filter(status = 'completed').count()
        pending_appointments = all_appointments.filter(status = ['pending' , 'confirmed']).count()
        doctors_visited = all_appointments.values('doctor').distinct().count()
        

    except Patient.DoesNotExist:
        has_profile = False
        patient_profile = None
        total_appointments = 0
        completed_appointments = 0
        pending_appointments = 0
        doctors_visited = 0

    context = {
        'has_profile' : has_profile,
        'patient_profile' : patient_profile,
        'total_appointments' : total_appointments,
        'completed_appointments' : completed_appointments,
        'pending_appointments' : pending_appointments,
        'doctors_visited' : doctors_visited,
    }
    
    return render(request , 'users/patient_dashboard.html' , context)



@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor':
        return redirect('patient_dashboard')
    
    # Get doctor profile
    try:
        doctor = Doctor.objects.get(user=request.user)
        has_profile = True
        
        today = date.today()
        start_of_week = today - timedelta(days=today.weekday())
        end_of_week = start_of_week + timedelta(days=6)
        
        # TODAY'S APPOINTMENTS
        today_appointments = Appointment.objects.filter(
            doctor=doctor,
            date=today
        ).count()
        
        # COMPLETED THIS WEEK
        weekly_completed = Appointment.objects.filter(
            doctor=doctor,
            status='completed',
            date__range=[start_of_week, end_of_week]
        ).count()
        
        # PENDING APPROVALS
        pending_approvals = Appointment.objects.filter(
            doctor=doctor,
            status='pending'
        ).count()
        
        # TODAY'S SCHEDULE with patient data
        today_schedule = Appointment.objects.filter(
            doctor=doctor,
            date=today
        ).select_related('patient').order_by('time')
        
        # Note: 'patient' is a ForeignKey to User, so we can access patient.username, etc.
        
    except Doctor.DoesNotExist:
        doctor = None
        has_profile = False
        today_appointments = 0
        weekly_completed = 0
        pending_approvals = 0
        today_schedule = []
        average_rating = 4.8
    
    context = {
        'doctor': doctor,
        'has_profile': has_profile,
        'today_appointments': today_appointments,
        'weekly_completed': weekly_completed,
        'pending_approvals': pending_approvals,
        'average_rating': 4.8,  # Placeholder for now
        'today_schedule': today_schedule,
        'user': request.user,
    }
    
    return render(request, 'users/doctor_dashboard.html', context)