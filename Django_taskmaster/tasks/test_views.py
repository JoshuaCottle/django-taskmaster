from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Category, Task


class HomeViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Work")
        self.task_soon = Task.objects.create(
            title="Soon task",
            due_date=date.today() + timedelta(days=1),
            category=self.category,
            completed=False,
        )
        self.task_later = Task.objects.create(
            title="Later task",
            due_date=date.today() + timedelta(days=7),
            category=self.category,
            completed=False,
        )
        self.done_task = Task.objects.create(
            title="Done task",
            due_date=date.today() + timedelta(days=2),
            category=self.category,
            completed=True,
        )

    def test_home_view_renders_template(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tasks/index.html")

    def test_home_view_context_contains_form_and_tasks(self):
        response = self.client.get(reverse("home"))
        self.assertIn("form", response.context)
        self.assertIn("todo_tasks", response.context)
        self.assertIn("done_tasks", response.context)
        self.assertIn(self.task_soon, response.context["todo_tasks"])
        self.assertIn(self.done_task, response.context["done_tasks"])

    def test_home_view_orders_tasks_by_due_date_desc(self):
        response = self.client.get(reverse("home"))
        todo_tasks = list(response.context["todo_tasks"])
        self.assertEqual(todo_tasks[0], self.task_later)
        self.assertEqual(todo_tasks[1], self.task_soon)

    def test_home_view_post_creates_task(self):
        payload = {
            "title": "New task",
            "due_date": (date.today() + timedelta(days=3)).isoformat(),
            "category": self.category.id,
        }
        response = self.client.post(reverse("home"), payload)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title="New task").exists())

    def test_home_view_post_invalid_shows_errors(self):
        response = self.client.post(reverse("home"), {"title": ""})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)

    def test_home_view_no_tasks_shows_empty_messages(self):
        Task.objects.all().delete()
        response = self.client.get(reverse("home"))
        self.assertContains(response, "No tasks to do yet.")
        self.assertContains(response, "No completed tasks yet.")