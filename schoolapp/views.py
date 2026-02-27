from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm


# Create your views here.
def index(request):
    return render(request,'user/index.html')
#crud
#c-create-add a record into db
def create_student(request):
    form=StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request,'Student created successfully')
        return redirect('students')

    return render(request,'admin/studentform.html',{'form':form})

#r-read-fetching all recordings from db
def read_students(request):
    students=Student.objects.all()

    return render(request,'admin/admindashboard.html',{'students':students})

#update-updates a record
def update_student(request,id):
    student=get_object_or_404(Student,pk=id)
    form=StudentForm(request.POST or None,instance=student)
    if form.is_valid():
        form.save()
        messages.success(request,'Student is added successfully')
        return redirect('students')

    return render(request,'admin/studentform.html',{'form':form})

#d- delete-deletes a record
def delete_student(request,id):
   student=get_object_or_404(Student,pk=id)
   student.delete()
   return redirect('students')

#create user
def register_user(request):
    form=UserCreationForm()
    return render(request,'user/register.html',{'form':form})