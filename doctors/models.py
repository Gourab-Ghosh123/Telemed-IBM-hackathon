from django.db import models
from users.models import User
# Create your models here.




class Specialization(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    


class Doctor(models.Model):
    user = models.OneToOneField(User , on_delete = models.CASCADE)
    specialization = models.ForeignKey(Specialization , on_delete = models.SET_NULL , null = True)
    experience = models.IntegerField()
    availability = models.BooleanField(default = True)
    consultation_fee = models.DecimalField(max_digits = 10 , decimal_places = 2 , default = 0.00)

    def __str__(self):
        return f"Dr. {self.user.username}"