from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:student_id>/',views.student_detail,name = 'student_detail'),
    path('add/',views.add_student,name='add_student'),
    path('<int:student_id>/edit/',views.edit_student,name='edit_student'),
]