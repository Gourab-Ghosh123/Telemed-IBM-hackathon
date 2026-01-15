from django import forms
from django.core.exceptions import ValidationError
from.models import Appointment
from doctors.models import Doctor
from datetime import date , timedelta
import datetime


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['date' , 'time' , 'reason' , 'symptoms']
        widgets = {
            'date' : forms.DateInput(attrs = {
                'type' : 'date',
                'class' : 'form-control',
                'placeholder' : 'Select-date',
            }),

            'time' : forms.TimeInput(attrs = {
                'type' : 'time',
                'class' : 'form-control',
                'placeholder' : 'Select-time',
            }),

            'reason' : forms.Textarea(attrs = {
                'rows' : 2,
                'class' : 'form-control',
                'placeholder' : 'Reason for appointment....',
            }),

            'symptoms' : forms.Textarea(attrs = {
                'rows' : 3,
                'class' : 'form-control',
                'placeholder' : 'Describe your Symptoms....',
            }),
        }
         
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set minimum date to today
        self.fields['date'].widget.attrs['min'] = date.today().strftime('%Y-%m-%d')


    def clean_date(self):
        selected_date = self.cleaned_data.get('date')
        
        if selected_date < date.today():
            raise ValidationError("Cannot book appointments in the past!")
        
        # Optional: Max 3 months in advance
        max_date = date.today() + timedelta(days=90)
        if selected_date > max_date:
            raise ValidationError("Cannot book more than 3 months in advance!")
        
        return selected_date
    
    def clean_time(self):
        selected_time = self.cleaned_data.get('time')
        
        #Basic time validation (9 AM to 6 PM)
        if selected_time:
            if selected_time < datetime.time(9, 0):
                raise ValidationError("Clinic opens at 9:00 AM!")
            if selected_time > datetime.time(18, 0):
                raise ValidationError("Clinic closes at 6:00 PM!")
        
        return selected_time