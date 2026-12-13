from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from student.models import Student
from teacher.models import Teacher


class ManagementPagesTests(TestCase):
    def setUp(self):
        self.year = timezone.localdate().year
        Student.objects.create(student_id=f"SC-{self.year}-001", first_name="Ana", last_name="Santos", email="ana@example.com", course="BSIT", year_level=2)
        Student.objects.create(student_id=f"SC-{self.year}-002", first_name="Ben", last_name="Reyes", email="ben@example.com", course="BSCS", year_level=3)
        Teacher.objects.create(teacher_id=f"TC-{self.year}-001", first_name="Mia", last_name="Cruz", email="mia@example.com", department="Computing")

    def test_create_forms_preview_next_ids(self):
        student_response = self.client.get(reverse("student:student_create"))
        teacher_response = self.client.get(reverse("teacher:teacher_create"))
        self.assertEqual(student_response.context["form"]["student_id"].value(), f"SC-{self.year}-003")
        self.assertEqual(teacher_response.context["form"]["teacher_id"].value(), f"TC-{self.year}-002")

    def test_student_sequence_continues_after_legacy_id(self):
        Student.objects.create(student_id=f"{self.year}-009", first_name="Legacy", last_name="Record", email="legacy@example.com", course="BSIT", year_level=1)
        response = self.client.get(reverse("student:student_create"))
        self.assertEqual(response.context["form"]["student_id"].value(), f"SC-{self.year}-010")

    def test_dashboard_counts_records(self):
        response = self.client.get(reverse("dashboard"))
        self.assertContains(response, "1")
        self.assertEqual(response.status_code, 200)

    def test_student_course_filter_only_shows_selected_course(self):
        response = self.client.get(reverse("student:student_list"), {"course": "BSIT"})
        self.assertContains(response, f"SC-{self.year}-001")
        self.assertNotContains(response, f"SC-{self.year}-002")
        self.assertContains(response, 'value="BSIT" selected')

    def test_course_filter_is_preserved_in_pagination_links(self):
        for number in range(3, 13):
            Student.objects.create(student_id=f"S-{number:03d}", first_name="Test", last_name="Student", email=f"s{number}@example.com", course="BSIT", year_level=1)
        response = self.client.get(reverse("student:student_list"), {"course": "BSIT"})
        self.assertContains(response, "Page 1 of 2")
        self.assertContains(response, "course=BSIT&amp;page=2")

    def test_student_create_update_and_delete_use_post(self):
        url = reverse("student:student_create")
        response = self.client.post(url, {"student_id": "MANUAL-ID-IGNORED", "first_name": "Lee", "last_name": "Tan", "email": "lee@example.com", "course": "BSIT", "year_level": "1", "contact_number": ""})
        self.assertRedirects(response, reverse("student:student_list"))
        student = Student.objects.get(email="lee@example.com")
        self.assertEqual(student.student_id, f"SC-{self.year}-003")
        response = self.client.post(reverse("student:student_update", args=[student.pk]), {"student_id": "MANUAL-ID-IGNORED", "first_name": "Lee", "last_name": "Lim", "email": "lee@example.com", "course": "BSCS", "year_level": "2", "contact_number": ""})
        self.assertRedirects(response, reverse("student:student_list"))
        student.refresh_from_db()
        self.assertEqual(student.last_name, "Lim")
        self.assertEqual(self.client.get(reverse("student:student_delete", args=[student.pk])).status_code, 200)
        response = self.client.post(reverse("student:student_delete", args=[student.pk]))
        self.assertRedirects(response, reverse("student:student_list"))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())

    def test_duplicate_ids_and_invalid_student_data_are_rejected(self):
        response = self.client.post(reverse("student:student_create"), {"student_id": "S-001", "first_name": "New", "last_name": "Student", "email": "not-an-email", "course": "BSIT", "year_level": "5", "contact_number": ""})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 2)
        self.assertTrue(response.context["form"].errors)

    def test_teacher_crud_and_ten_record_pagination(self):
        response = self.client.post(reverse("teacher:teacher_create"), {"teacher_id": "MANUAL-ID-IGNORED", "first_name": "Noah", "last_name": "Lee", "email": "noah@example.com", "department": "Science", "contact_number": ""})
        self.assertRedirects(response, reverse("teacher:teacher_list"))
        teacher = Teacher.objects.get(email="noah@example.com")
        self.assertEqual(teacher.teacher_id, f"TC-{self.year}-002")
        response = self.client.post(reverse("teacher:teacher_update", args=[teacher.pk]), {"teacher_id": "MANUAL-ID-IGNORED", "first_name": "Noah", "last_name": "Lee", "email": "noah@example.com", "department": "Mathematics", "contact_number": ""})
        self.assertRedirects(response, reverse("teacher:teacher_list"))
        teacher.refresh_from_db()
        self.assertEqual(teacher.department, "Mathematics")
        for number in range(3, 12):
            Teacher.objects.create(teacher_id=f"T-{number:03d}", first_name="Test", last_name=f"Teacher{number}", email=f"t{number}@example.com", department="Computing")
        response = self.client.get(reverse("teacher:teacher_list"))
        self.assertEqual(response.context["page_obj"].paginator.per_page, 10)
        self.assertEqual(response.context["page_obj"].paginator.num_pages, 2)
        self.client.post(reverse("teacher:teacher_delete", args=[teacher.pk]))
        self.assertFalse(Teacher.objects.filter(pk=teacher.pk).exists())
