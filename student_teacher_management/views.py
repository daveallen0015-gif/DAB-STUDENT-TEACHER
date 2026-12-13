from django.shortcuts import render
from student.models import Student
from teacher.models import Teacher

def dashboard(request):
    return render(request, "student/dashboard.html", {"student_count": Student.objects.count(), "teacher_count": Teacher.objects.count()})
