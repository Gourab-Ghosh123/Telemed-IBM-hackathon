from django.db import models
from users.models import User

# Create your models here.


class MedicalRecord(models.Model):
    patient = models.ForeignKey(User , on_delete=models.CASCADE)
    file = models.FileField(upload_to='records/')
    uploaded_at = models.DateTimeField(auto_now_add=True)