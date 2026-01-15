from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Doctor , Specialization
from .forms import DoctorProfileForm

# Create your views here.

@login_required
def create_doctor_profile(request):
    if request.user.role != 'doctor':
        return redirect('patient_dashboard')
    
    if Doctor.objects.filter(user = request.user).exists():
        return redirect('doctor_dashboard')
    
    if request.method == 'POST':
        form = DoctorProfileForm(request.POST)

        if form.is_valid():
            profile = form.save(commit = False)
            profile.user = request.user
            profile.save()
            messages.success(request , "Profile has been Successfully Created!")
            return redirect('doctor_dashboard')
        
    else:
        form = DoctorProfileForm()

    return render(request , 'doctors/create_profile.html' , {'form' : form})





@login_required
def update_doctor_profile(request):
    if request.user.role != 'doctor':
        return redirect('patient_dashboard')
    
    profile = get_object_or_404(Doctor , user = request.user)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST , instance = profile)
        if form.is_valid():
            form.save()
            messages.success(request , "Profile has been updated Succesfully!")
            return redirect('doctor_dashboard')
        
    else:
        form = DoctorProfileForm(instance = profile)

    return render(request , 'doctors/update_profile.html' , {'form' : form})
    

def doctor_list(request):
    doctors = Doctor.objects.filter(availability = True)
    specializations = Specialization.objects.all()

    return render(request , 'doctors/list.html' , {
        'doctors' : doctors,
        'specializations' : specializations,
    })

def doctor_detail(request , doctor_id):
    doctor = get_object_or_404(Doctor , id = doctor_id , availability = True)

    return render(request , 'doctors/doctor_detail.html' , {'doctor' : doctor})