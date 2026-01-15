from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class PatientSignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15 , required=True)
    date_of_birth = forms.DateField(
        widget = forms.DateInput(attrs = {'type' : 'date'}),
        required = True
    )

    class Meta:
        model = User
        fields = ['username' , 'email' , 'phone' , 'date_of_birth' , 'password1' , 'password2']


    def save(self , commit = True):
        user = super().save(commit=False)
        user.role = 'patient'
        if commit:
            user.save()   
        return user
        

class DoctorSignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15 , required=True)
    date_of_birth = forms.DateField(
        widget = forms.DateInput(attrs = {'type' : 'date'}),
        required = True
    )

    class Meta:
        model = User
        fields = ['username' , 'email' , 'phone' , 'date_of_birth' , 'password1' , 'password2']

    
    def save(self , commit = True):
        user = super().save(commit=False)
        user.role = 'doctor'
        if commit:
            user.save()
        return user
    

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget = forms.PasswordInput)