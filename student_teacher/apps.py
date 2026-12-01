from django.apps import AppConfig


class StudentTeacherConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "student_teacher"
    # Keep the existing database table names and migration history intact.
    label = "records"
