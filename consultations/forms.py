from django import forms

class JoinConsultationForm(forms.Form):
    room_name = forms.CharField(widget = forms.HiddenInput())