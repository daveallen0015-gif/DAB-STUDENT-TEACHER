from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from .base_models import SequentialCodeModel


class Student(SequentialCodeModel):
    code_field = "student_id"
    code_prefix = "SC"
    COURSES = [("BSIT", "BSIT"), ("BSCS", "BSCS"), ("BSIS", "BSIS"), ("Other", "Other")]
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=20, choices=COURSES)
    year_level = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(4)])
    contact_number = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ["last_name", "first_name", "student_id"]
        db_table = "records_student"

    def __str__(self):
        return f"{self.student_id} ? {self.first_name} {self.last_name}"
