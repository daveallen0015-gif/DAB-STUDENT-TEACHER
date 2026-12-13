# Campus Desk: Student and Teacher Management

A Django and PostgreSQL CRUD application based on the supplied Module 8 slides and instructor recording. The recording specifically calls for both student and teacher management, a designed header and footer, course filtering (including BSIT and BSCS), and pagination; the list pages show 10 records per page.

## Requirements

- Python 3.10 or newer
- PostgreSQL 14 or newer, running locally or remotely
- The Python packages listed in `requirements.txt`
- A project virtual environment in `.venv/`

## File architecture

```text
student_teacher_management/ Django project configuration and root URLs
  settings.py           PostgreSQL configuration loaded from the root .env file
student/                Student models, forms, views, URLs, admin, migrations, tests, templates
teacher/                Teacher models, forms, views, URLs, admin, migrations, templates
student_teacher_management/views.py  Shared dashboard view
student/templates/student/ Shared dashboard and student pages
teacher/templates/teacher/ Teacher pages
static/styles.css       Shared responsive application styles
.venv/                  Isolated Python packages for this project (created locally)
.env                    Local PostgreSQL and Django settings (not committed)
.env.example            Safe template for local settings
manage.py               Django management commands
requirements.txt        Python dependencies
```

## Install and configure

In PowerShell, from this project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This workspace's Python distribution does not include `ensurepip`. Its `.venv` was initialized without pip and then populated using the base Python's pip. To recreate the same environment on this machine, use:

```powershell
python -m venv --without-pip .venv
python -m pip install --target ".venv\Lib\site-packages" pip -r requirements.txt
\.venv\Scripts\Activate.ps1
```

The local `.env` file is already in the project. Update `POSTGRES_DB` to the database name you create, and enter the password for the `postgres` role. The project loads `.env` automatically; it is excluded from version control. The student and teacher apps retain the existing `records_student` and `records_teacher` PostgreSQL table names, so existing data stays in place during the app split. If you need to recreate the local settings file, copy `.env.example` first.

```powershell
notepad .env
```

Settings read those values and use PostgreSQL as the database backend. On Render, either set `DATABASE_URL` to the PostgreSQL connection URL or provide the individual `POSTGRES_*` values. No SQLite fallback is configured. `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` can also be set through environment variables for deployments.

## Migrate and run

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py check
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The admin site is at `/admin/`; create an admin login with `python manage.py createsuperuser` if needed.

## Features

- Dashboard counts and navigation for students and teachers.
- Full create, read, update, and delete flows for both record types. Delete confirmation pages submit with POST and include CSRF tokens.
- Student IDs are shown and assigned automatically as `SC-<year>-001`; teacher IDs use `TC-<year>-001`. Each type keeps its own annual sequence, and existing legacy IDs are counted when choosing the next student number.
- Student course filter using Django ORM queries; the selected course stays selected and remains in pagination links.
- Ten records per page with first, previous, numbered, next, and last navigation.
- ModelForm validation for required values, email addresses, unique student and teacher IDs, unique email addresses, and student year levels 1–4.
- Shared responsive Bootstrap 5 layout with header, footer, forms, tables, and empty states.

Run the included application tests after configuring a working PostgreSQL connection:

```powershell
python manage.py test student
```
