from django.urls import path
from . import views

urlpatterns = [
    path('start/<int:appointment_id>/' , views.start_consultation , name = 'start_consultation'),
    path('join/<int:appointment_id>/' , views.join_consultation , name = 'join_consultation'),
    path('end/<int:appointment_id>/' , views.end_consultation , name = 'end_consultation'),
]