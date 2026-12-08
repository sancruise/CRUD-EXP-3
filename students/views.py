
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

def add(request):
    if request.method == 'POST':
        name = request.POST['name']
        roll_number = request.POST['roll_number']
        department = request.POST['department']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            department=department,
            email=email
        )
        return redirect('home')

    return redirect('home')

def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.save()
        return redirect('home')

    return redirect('home')

def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')
