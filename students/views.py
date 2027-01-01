from django.shortcuts import render,get_object_or_404,redirect
from django.http import  HttpResponse
from students.models import Student


def home(request):
    return HttpResponse("Welcome to Student Management System")

def student_detail(request,student_id):
    student = get_object_or_404(Student,id = student_id)
    return render(request, 'students/student_detail.html', {'student': student})

def add_student(request):

    if request.method == "POST":
        name = request.POST.get('name')
        roll_number = request.POST.get('roll_number')
        branch = request.POST.get('branch')

        student = Student.objects.create(
            name = name,
            roll_number = roll_number,
            branch = branch
        )

        return redirect('student_detail',student_id = student.id)
    return render(request,'students/add_student.html')


# Create your views here.
