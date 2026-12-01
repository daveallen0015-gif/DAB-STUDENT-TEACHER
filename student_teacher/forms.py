from django import forms
from .models import Student, Teacher


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            field.widget.attrs["class"] = (field.widget.attrs.get("class", "") + f" {css_class}").strip()


class StudentForm(BootstrapModelForm):
    class Meta:
        model = Student
        fields = ["student_id", "first_name", "last_name", "email", "course", "year_level", "contact_number"]
        widgets = {"course": forms.Select(attrs={"class": "form-select"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["student_id"].disabled = True
        self.fields["student_id"].help_text = "Automatically assigned; the next available ID is shown."
        if self.instance._state.adding:
            self.initial["student_id"] = Student.next_code()

    def save(self, commit=True):
        if self.instance._state.adding:
            self.instance.student_id = Student.next_code()
        return super().save(commit=commit)


class TeacherForm(BootstrapModelForm):
    class Meta:
        model = Teacher
        fields = ["teacher_id", "first_name", "last_name", "email", "department", "contact_number"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["teacher_id"].disabled = True
        self.fields["teacher_id"].help_text = "Automatically assigned; the next available ID is shown."
        if self.instance._state.adding:
            self.initial["teacher_id"] = Teacher.next_code()

    def save(self, commit=True):
        if self.instance._state.adding:
            self.instance.teacher_id = Teacher.next_code()
        return super().save(commit=commit)
