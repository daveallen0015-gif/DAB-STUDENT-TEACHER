from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import StudentForm
from .models import Student

PAGE_SIZE = 10

def student_list(request):
    selected_course = request.GET.get("course", "")
    students = Student.objects.all()
    if selected_course in {v for v, _ in Student.COURSES}: students = students.filter(course=selected_course)
    else: selected_course = ""
    page_obj = Paginator(students, PAGE_SIZE).get_page(request.GET.get("page"))
    return render(request, "student/student_list.html", {"page_obj": page_obj, "students": page_obj.object_list, "selected_course": selected_course, "courses": Student.COURSES})

@require_http_methods(["GET", "POST"])
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid(): form.save(); return redirect("student:student_list")
    return render(request, "student/student_form.html", {"form": form, "title": "Add student", "cancel_url": "student:student_list"})

@require_http_methods(["GET", "POST"])
def student_update(request, pk):
    obj = get_object_or_404(Student, pk=pk); form = StudentForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid(): form.save(); return redirect("student:student_list")
    return render(request, "student/student_form.html", {"form": form, "title": "Edit student", "cancel_url": "student:student_list"})

@require_http_methods(["GET", "POST"])
def student_delete(request, pk):
    obj = get_object_or_404(Student, pk=pk)
    if request.method == "POST": obj.delete(); return redirect("student:student_list")
    return render(request, "student/confirm_delete.html", {"object": obj, "kind": "student", "cancel_url": "student:student_list"})
