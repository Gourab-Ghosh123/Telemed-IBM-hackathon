from django.urls import path
from .import views
from users import views as user_views

urlpatterns = [
    path('create_doc_profile/' , views.create_doctor_profile , name = 'create_doctor_profile'),
    path('update_profile/' , views.update_doctor_profile , name = 'update_doctor_profile'),
    # path('dashboard/' , views.doctor_dashboard , name = 'doctor_dashboard'),
    path('dashboard/', user_views.doctor_dashboard, name='doctor_dashboard'),
    path('list/' , views.doctor_list , name = 'doctor_list'),
    path('<int:doctor_id>/' , views.doctor_detail , name = 'doctor_detail'),
]