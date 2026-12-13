from django.db import migrations, models
import django.core.validators

class CreateModelIfMissing(migrations.CreateModel):
    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        model = to_state.apps.get_model(app_label, self.name)
        if model._meta.db_table not in schema_editor.connection.introspection.table_names():
            super().database_forwards(app_label, schema_editor, from_state, to_state)

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        # Keep legacy data and tables if this migration is rolled back.
        return

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        CreateModelIfMissing(
                name="Student",
                fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("student_id", models.CharField(max_length=20, unique=True)), ("first_name", models.CharField(max_length=100)), ("last_name", models.CharField(max_length=100)), ("email", models.EmailField(max_length=254, unique=True)), ("course", models.CharField(choices=[("BSIT", "BSIT"), ("BSCS", "BSCS"), ("BSIS", "BSIS"), ("Other", "Other")], max_length=20)), ("year_level", models.PositiveSmallIntegerField(validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(4)])), ("contact_number", models.CharField(blank=True, max_length=20))],
                options={"ordering": ["last_name", "first_name", "student_id"], "db_table": "records_student"},
            ),
    ]
