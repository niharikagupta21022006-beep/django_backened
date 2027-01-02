from django.shortcuts import render,get_object_or_404,redirect
from django.http import  HttpResponse
from students.models import Student
from .forms import StudentForm


def home(request):
    return HttpResponse("Welcome to Student Management System")

def student_detail(request,student_id):
    student = get_object_or_404(Student,id = student_id)
    return render(request, 'students/student_detail.html', {'student': student})

def add_student(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            roll_number = form.cleaned_data['roll_number']
            branch = form.cleaned_data['branch']

            student = Student.objects.create(
            name = name,
            roll_number = roll_number,
            branch = branch
            )

            return redirect('student_detail',student_id = student.id)
    else:
        form = StudentForm()
    return render(request,'students/add_student.html',{'form' :form})


# Create your views here.
