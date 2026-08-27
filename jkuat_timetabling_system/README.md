# JKUAT Academic Timetabling & Examination Scheduling System

Starter architecture for a Django-based system that supports:

- Admin authentication and role-based access
- Timetable creation from scratch
- Import from Excel, CSV, PDF and DOC/DOCX
- Validation and conflict detection
- Constraint-based optimization with OR-Tools
- Timetable versioning and approval
- Publishing to lecturers and students
- Downloading and printing corrected/approved timetables
- Main and supplementary examination scheduling
- PostgreSQL, Redis and Celery-ready architecture

## Recommended stack

- Python 3.12+
- Django
- Django REST Framework
- PostgreSQL
- Google OR-Tools
- Celery + Redis
- openpyxl
- pandas
- python-docx
- pypdf
- reportlab

## Important

PDF/DOC import must be treated as a parsing/normalization step. Different university documents have different layouts, so the system should preview extracted data and require admin confirmation before importing it into the database.

## Start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The project is intentionally a clean foundation. We should finalize the SRS, database relationships and scheduling constraints before implementing the optimization engine.
