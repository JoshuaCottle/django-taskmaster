# Django Taskmaster

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Django](https://img.shields.io/badge/Django-6.0-green)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A task management web application built with Django. Organise tasks by category, set due dates, and track completion — all within a clean single-page interface.

## About

This project was built to practice full-stack Django development, covering the complete request/response cycle: URL routing, class-less function views, ModelForm validation, ORM queries, and template rendering. It also demonstrates test-driven habits with a dedicated test suite covering views and forms.

## Features

- Create tasks with a title, due date, and category
- Assign tasks to categories for organisation
- Toggle tasks between to-do and done
- Delete tasks
- Tasks sorted by completion status, due date, and title

## Tech Stack

- **Backend:** Django 6.0
- **Database:** SQLite (development) / PostgreSQL (production via `dj-database-url` + `psycopg`)
- **Forms:** django-crispy-forms with Bootstrap 5

## Project Structure

```
Django_taskmaster/
├── taskmaster/          # Project settings and URL configuration
├── tasks/               # Main app (models, views, forms, templates)
│   ├── models.py        # Category and Task models
│   ├── views.py         # home, toggle_task, delete_task views
│   ├── forms.py         # TaskForm
│   ├── templates/       # HTML templates
│   └── static/          # CSS styles
├── manage.py
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Django_taskmaster
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create an `env.py` file in the project root (or set environment variables directly):
   ```python
   import os
   os.environ["SECRET_KEY"] = "your-secret-key"
   os.environ["DEBUG"] = "True"
   # Optional: set DATABASE_URL for PostgreSQL
   # os.environ["DATABASE_URL"] = "postgres://user:password@localhost/dbname"
   ```

5. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for admin access)
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/` in your browser.

## URL Routes

| URL | View | Description |
|-----|------|-------------|
| `/` | `home` | Main task list and add-task form |
| `/tasks/<id>/toggle/` | `toggle_task` | Mark a task complete/incomplete |
| `/tasks/<id>/delete/` | `delete_task` | Delete a task |
| `/admin/` | Django admin | Admin interface |

## Running Tests

```bash
python manage.py test tasks
```

The test suite covers:

- **View tests** (`test_views.py`) — HTTP status codes, template rendering, context data, task creation via POST, form error handling, and empty-state messages
- **Form tests** (`test_forms.py`) — valid submissions, missing required fields, and field length validation

## Key Technical Highlights

| Area | Detail |
|------|--------|
| ORM | Filtered querysets with `select_related` to avoid N+1 queries |
| Security | CSRF protection on all state-changing POST endpoints; `@require_POST` decorator prevents accidental GET mutations |
| Forms | `ModelForm` with custom widget for native date picker |
| Database | SQLite for local dev; production-ready with PostgreSQL via `dj-database-url` |
| Styling | django-crispy-forms with Bootstrap 5 for consistent, accessible form rendering |

## Possible Improvements

- User authentication so each user manages their own tasks
- REST API with Django REST Framework
- Due-date reminder emails via Celery + Django's email backend
- Drag-and-drop task reordering
- Deploy to Railway / Render with PostgreSQL

## License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).
