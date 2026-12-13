from django.db import models
from .base_models import SequentialCodeModel


class Teacher(SequentialCodeModel):
    code_field = "teacher_id"
    code_prefix = "TC"
    teacher_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=120)
    contact_number = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ["last_name", "first_name", "teacher_id"]
        db_table = "records_teacher"

    def __str__(self):
        return f"{self.teacher_id} ? {self.first_name} {self.last_name}"
