from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LoginForm, StudentForm
from .models import Student


def login_view(request):
    """Login view with session-based authentication"""
    if request.user.is_authenticated:
        return redirect('add_student')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('add_student')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm()
    
    return render(request, 'students/login.html', {'form': form})


def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')


@login_required
def add_student(request):
    """Add student with marks entry form"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student '{student.name}' added successfully with grade {student.grade}!")
            return redirect('add_student')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm()
    
    return render(request, 'students/add_student.html', {'form': form})


@login_required
def student_list(request):
    """Display list of all students with their grades"""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})
