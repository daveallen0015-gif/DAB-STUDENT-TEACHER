from django import forms
from .models import Teacher

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["teacher_id", "first_name", "last_name", "email", "department", "contact_number"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            field.widget.attrs["class"] = (field.widget.attrs.get("class", "") + " " + css).strip()
        self.fields["teacher_id"].disabled = True
        self.fields["teacher_id"].help_text = "Automatically assigned; the next available ID is shown."
        if self.instance._state.adding:
            self.initial["teacher_id"] = Teacher.next_code()

    def save(self, commit=True):
        if self.instance._state.adding:
            self.instance.teacher_id = Teacher.next_code()
        return super().save(commit=commit)
