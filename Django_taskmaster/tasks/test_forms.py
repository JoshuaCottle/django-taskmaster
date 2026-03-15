from datetime import date, timedelta

from django.test import TestCase

from .forms import TaskForm
from .models import Category


class TaskFormTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Personal")

    def test_task_form_valid_data(self):
        form = TaskForm(
            data={
                "title": "Buy groceries",
                "due_date": (date.today() + timedelta(days=1)).isoformat(),
                "category": self.category.id,
            }
        )
        self.assertTrue(form.is_valid())

    def test_task_form_missing_title_invalid(self):
        form = TaskForm(
            data={
                "title": "",
                "due_date": (date.today() + timedelta(days=1)).isoformat(),
                "category": self.category.id,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_task_form_missing_category_invalid(self):
        form = TaskForm(
            data={
                "title": "Buy groceries",
                "due_date": (date.today() + timedelta(days=1)).isoformat(),
                "category": "",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("category", form.errors)

    def test_task_form_title_too_long_invalid(self):
        form = TaskForm(
            data={
                "title": "x" * 201,
                "due_date": (date.today() + timedelta(days=1)).isoformat(),
                "category": self.category.id,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)