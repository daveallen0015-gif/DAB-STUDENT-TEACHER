import re

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone


class SequentialCodeModel(models.Model):
    code_field = None
    code_prefix = None

    class Meta:
        abstract = True

    @classmethod
    def next_code(cls, year=None):
        year = year or timezone.localdate().year
        field_prefix = f"{cls.code_prefix}-{year}-"
        legacy_prefix = f"{year}-"
        identifiers = cls.objects.filter(
            Q(**{f"{cls.code_field}__startswith": field_prefix})
            | Q(**{f"{cls.code_field}__startswith": legacy_prefix})
        ).values_list(cls.code_field, flat=True)
        used_numbers = [
            int(match.group(1))
            for identifier in identifiers
            if (match := re.search(r"(\d+)$", identifier))
        ]
        return f"{field_prefix}{max(used_numbers, default=0) + 1:03d}"

    def save(self, *args, **kwargs):
        if not getattr(self, self.code_field):
            setattr(self, self.code_field, self.next_code())
        super().save(*args, **kwargs)


class Student(SequentialCodeModel):
    code_field = "student_id"
    code_prefix = "SC"

    COURSES = [
        ("BSIT", "BSIT"),
        ("BSCS", "BSCS"),
        ("BSIS", "BSIS"),
        ("Other", "Other"),
    ]
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=20, choices=COURSES)
    year_level = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(4)])
    contact_number = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ["last_name", "first_name", "student_id"]

    def __str__(self):
        return f"{self.student_id} — {self.first_name} {self.last_name}"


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

    def __str__(self):
        return f"{self.teacher_id} — {self.first_name} {self.last_name}"
