from django.db import models
from apppointments.models import Appointment
from django.utils import timezone
# Create your models here.


class Consultation(models.Model):
    STATUS_CHOICES = (
        ('scheduled' , 'Scheduled'),
        ('active' , 'Active'),
        ('ended' , 'Ended'),
        ('cancelled' , 'Cancelled'),
    )

    appointment = models.OneToOneField(Appointment , on_delete = models.CASCADE)
    room_name = models.CharField(max_length = 100 , unique = True)
    status = models.CharField(max_length = 20 , choices = STATUS_CHOICES , default = 'scheduled')
    started_at = models.DateTimeField(null = True , blank = True)
    ended_at = models.DateTimeField(null = True , blank = True)
    duration = models.IntegerField(null = True , blank = True)
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"Consulation for {self.appointment}"
    
    def start_call(self):
        self.status = 'active'
        self.started_at = timezone.now()
        self.save()

    def end_call(self):
        self.status = 'ended'
        self.ended_at = timezone.now()
        if self.started_at:
            self.duration = (self.ended_at - self.started_at).seconds
        
        self.save()

        