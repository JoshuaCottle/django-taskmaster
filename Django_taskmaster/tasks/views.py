from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def home(request):
	if request.method == "POST":
		form = TaskForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect("home")
	else:
		form = TaskForm()

	todo_tasks = (
		Task.objects.filter(completed=False)
		.select_related("category")
		.order_by("-due_date", "title")
	)
	done_tasks = (
		Task.objects.filter(completed=True)
		.select_related("category")
		.order_by("-due_date", "title")
	)

	return render(
		request,
		"tasks/index.html",
		{
			"form": form,
			"todo_tasks": todo_tasks,
			"done_tasks": done_tasks,
		},
	)


@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("home")


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.delete()
    return redirect("home")
