from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class User(AbstractUser):
    ROLE_CHOICES = (
        ('patient' , 'Patient'),
        ('doctor' , 'Doctor'),
    )
    role = models.CharField(max_length=10 , choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15 , blank=True)
    date_of_birth = models.DateField(null=True , blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
    

class Patient(models.Model):
    user = models.OneToOneField(User , on_delete = models.CASCADE)
    date_of_birth = models.DateField(null = True , blank = True)
    blood_group = models.CharField(max_length = 10 , blank = True)
    allergies = models.TextField(blank = True)