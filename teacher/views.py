from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import TeacherForm
from .models import Teacher

PAGE_SIZE = 10

def teacher_list(request):
    departments = list(Teacher.objects.order_by("department").values_list("department", flat=True).distinct())
    selected_department = request.GET.get("department", ""); teachers = Teacher.objects.all()
    if selected_department in departments: teachers = teachers.filter(department=selected_department)
    else: selected_department = ""
    page_obj = Paginator(teachers, PAGE_SIZE).get_page(request.GET.get("page"))
    return render(request, "teacher/teacher_list.html", {"page_obj": page_obj, "teachers": page_obj.object_list, "departments": departments, "selected_department": selected_department})

@require_http_methods(["GET", "POST"])
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid(): form.save(); return redirect("teacher:teacher_list")
    return render(request, "teacher/teacher_form.html", {"form": form, "title": "Add teacher", "cancel_url": "teacher:teacher_list"})

@require_http_methods(["GET", "POST"])
def teacher_update(request, pk):
    obj = get_object_or_404(Teacher, pk=pk); form = TeacherForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid(): form.save(); return redirect("teacher:teacher_list")
    return render(request, "teacher/teacher_form.html", {"form": form, "title": "Edit teacher", "cancel_url": "teacher:teacher_list"})

@require_http_methods(["GET", "POST"])
def teacher_delete(request, pk):
    obj = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST": obj.delete(); return redirect("teacher:teacher_list")
    return render(request, "teacher/confirm_delete.html", {"object": obj, "kind": "teacher", "cancel_url": "teacher:teacher_list"})
