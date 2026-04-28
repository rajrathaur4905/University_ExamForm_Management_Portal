# Student Portal (College Assignment)

A small Django-based student portal for submitting exam forms and logging in. IT is a college assignment demonstrating a basic Django app with form handling, templates, and simple views.

## Features

- Student login page
- Exam form submission (name, year, phone, address, file upload)
- Submission success page and simple dashboard

## Structure

- `manage.py` — Django management script
- `exams/` — main app with models, views, forms, templates
- `student_portal/` — project settings and URL configuration

## Requirements

- Python 3.8+ (virtual environment recommended)
- Django 3.x or 4.x

## Quick setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# or Windows (cmd)
venv\Scripts\activate.bat
```

2. Install requirements (example):

```bash
pip install requirements.txt
```

3. Apply migrations and run the server:

```bash
python manage.py migrate
python manage.py runserver
```

4. Open the app at `http://127.0.0.1:8000/` and use the login page to access the exam form.

## Note

- This repository is a college assignment — no production hardening or security features are included.
