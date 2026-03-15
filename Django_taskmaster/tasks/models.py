from django.db import models


class Category(models.Model):
	name = models.CharField(max_length=100, unique=True)

	class Meta:
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name


class Task(models.Model):
	title = models.CharField(max_length=200)
	due_date = models.DateField(null=True, blank=True)
	completed = models.BooleanField(default=False)
	category = models.ForeignKey(
		Category,
		on_delete=models.CASCADE,
		related_name="tasks",
	)

	class Meta:
		ordering = ["completed", "due_date", "title"]

	def __str__(self) -> str:
		return self.title
