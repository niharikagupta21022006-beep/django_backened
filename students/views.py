from django.shortcuts import render,get_object_or_404
from django.http import  HttpResponse
from students.models import Student

def home(request):
    return HttpResponse("Welcome to Student Management System")

def student_detail(request,student_id):
    student = get_object_or_404(Student,id = student_id)
    return render(request, 'students/student_detail.html', {'student': student})


# Create your views here.
