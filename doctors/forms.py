from django import forms
from .models import Doctor , Specialization

class DoctorProfileForm(forms.ModelForm):

    specialization = forms.ModelChoiceField(
        queryset = Specialization.objects.all(),
        empty_label = "Select Specialization",
        widget = forms.Select(attrs = {'class' : 'form-control'})
    )

    experience = forms.IntegerField(
        min_value = 0 ,
        max_value = 50 ,
        widget = forms.NumberInput(attrs = {
            'class' : 'form-control',
            'placeholder' : 'Years of Experience',
        })
    )

    consultation_fee = forms.DecimalField(
        min_value = 0 ,
        max_digits = 10 ,
        decimal_places = 2 ,
        widget = forms.NumberInput(attrs = {
            'class' : 'form-control',
            'placeholder' : 'Consultation Fee',
        })
    )

    class Meta:
        model = Doctor
        fields = ['specialization' , 'experience' , 'consultation_fee']

    
    def valid_experience(self):
        experience = self.cleaned_data.get('experience')
        if experience < 0:
            raise forms.ValidationError("Experience cannot be negative!")
        if experience > 50:
            raise forms.ValidationError("Experience limit exceeded!")
        return experience
    
    def valid_consultion_fee(self):
        fee = self.cleaned_data.get('consultation_fee')
        if fee < 0:
            raise forms.ValidationError("Fee cannot be negative!")
        if fee > 5000:
            raise forms.ValidationError("Fees seems to high , Please check!")
        return fee