from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher

PAGE_SIZE = 10


def dashboard(request):
    return render(request, "student_teacher/dashboard.html", {
        "student_count": Student.objects.count(),
        "teacher_count": Teacher.objects.count(),
    })


def student_list(request):
    selected_course = request.GET.get("course", "")
    students = Student.objects.all()
    valid_courses = {value for value, _label in Student.COURSES}
    if selected_course in valid_courses:
        students = students.filter(course=selected_course)
    else:
        selected_course = ""
    page_obj = Paginator(students, PAGE_SIZE).get_page(request.GET.get("page"))
    return render(request, "student_teacher/student_list.html", {
        "page_obj": page_obj,
        "students": page_obj.object_list,
        "selected_course": selected_course,
        "courses": Student.COURSES,
    })


def teacher_list(request):
    departments = list(Teacher.objects.order_by("department").values_list("department", flat=True).distinct())
    selected_department = request.GET.get("department", "")
    teachers = Teacher.objects.all()
    if selected_department in departments:
        teachers = teachers.filter(department=selected_department)
    else:
        selected_department = ""
    page_obj = Paginator(teachers, PAGE_SIZE).get_page(request.GET.get("page"))
    return render(request, "student_teacher/teacher_list.html", {
        "page_obj": page_obj,
        "teachers": page_obj.object_list,
        "departments": departments,
        "selected_department": selected_department,
    })


@require_http_methods(["GET", "POST"])
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student_teacher/form.html", {"form": form, "title": "Add student", "cancel_url": "student_list"})


@require_http_methods(["GET", "POST"])
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student_teacher/form.html", {"form": form, "title": "Edit student", "cancel_url": "student_list"})


@require_http_methods(["GET", "POST"])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")
    return render(request, "student_teacher/confirm_delete.html", {"object": student, "kind": "student", "cancel_url": "student_list"})


@require_http_methods(["GET", "POST"])
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "student_teacher/form.html", {"form": form, "title": "Add teacher", "cancel_url": "teacher_list"})


@require_http_methods(["GET", "POST"])
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "student_teacher/form.html", {"form": form, "title": "Edit teacher", "cancel_url": "teacher_list"})


@require_http_methods(["GET", "POST"])
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        return redirect("teacher_list")
    return render(request, "student_teacher/confirm_delete.html", {"object": teacher, "kind": "teacher", "cancel_url": "teacher_list"})
