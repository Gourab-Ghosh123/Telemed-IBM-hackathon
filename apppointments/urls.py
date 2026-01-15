from django.urls import path
from .import views

urlpatterns = [
    path('book/<int:doctor_id>/' , views.book_appointment , name = 'book_appointment'),
    path('my_appointments/' , views.my_appointments , name = 'my_appointments'),
    path('detail/<int:appointment_id>/' , views.appointment_detail , name = 'appointment_detail'),
    path('status/<int:appointment_id>/status/<str:status>/' , views.update_appointment_status , name = 'update_appointment_status'),
    path('cancel/<int:appointment_id>/' , views.cancel_appointment , name = 'cancel_appointment'),
]