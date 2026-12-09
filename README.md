
# EX.NO: 03 - DEVELOP A DJANGO-BASED CRUD APPLICATION

## AIM
To develop a Django-based web application that performs Create, Read, Update and Delete operations on student records.

## ALGORITHM
1. Create a Django project and application.
2. Define the Student model.
3. Run migrations to create the database table.
4. Configure URL routing.
5. Create views for Add, View, Update and Delete operations.
6. Design the HTML page using forms and buttons.
7. Run the Django development server.
8. Perform all CRUD operations through the web browser.

## PROGRAM
## 1. models.py
```python
from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
        return self.name
```

## 2. views.py

```python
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


def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.save()

    return redirect('home')


def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')
```
## 3. students/urls.py
```python

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('update/<int:id>/', views.update, name='update'),
    path('delete/<int:id>/', views.delete, name='delete'),
]
```
## 4. StudentCRUD/urls.py
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]
```
## 5. home.html
The HTML template contains:
- Student name and email input fields.
- Add Student form.
- Student records table.
- Edit button for updating records.
- Delete button for removing records.

## 6. Database Migration
```
python manage.py makemigrations
python manage.py migrate
```
## 7.Run the Application
python manage.py runserver
Open http://127.0.0.1:8000/ in the browser.

The Django application uses Python, HTML, Django Framework and SQLite database to manage student records.

## OUTPUT
The application successfully performs:
1. Home Page
  <img width="1051" height="657" alt="image" src="https://github.com/user-attachments/assets/18f000a7-aa1a-4537-8ee4-f27ba007db33" />
2. Create – Add Student
   <img width="1032" height="657" alt="image" src="https://github.com/user-attachments/assets/fcbf73d3-4a4c-463a-bd62-6c8a9046603c" />
3. Read – View Student Details
   <img width="1252" height="962" alt="image" src="https://github.com/user-attachments/assets/ff5c40ba-6213-4a7f-8418-2cc8a9c98c1a" />
4. Update – Edit Student
  <img width="1018" height="427" alt="image" src="https://github.com/user-attachments/assets/fb6e63ef-4029-4e64-a7b7-22c2362e2a08" />
5. Delete – Remove Student
  <img width="1363" height="957" alt="image" src="https://github.com/user-attachments/assets/e177abec-7754-45cf-a167-7e9e48d1151e" />
 

## RESULT
A Django-based CRUD web application was successfully developed to perform Create, Read, Update and Delete operations on student records using SQLite as the backend database.

