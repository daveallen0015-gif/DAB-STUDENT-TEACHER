from django.contrib import admin
from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "first_name", "last_name", "course", "year_level", "email")
    list_filter = ("course", "year_level")
    search_fields = ("student_id", "first_name", "last_name", "email")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("teacher_id", "first_name", "last_name", "department", "email")
    list_filter = ("department",)
    search_fields = ("teacher_id", "first_name", "last_name", "email")
