from django.db import models

class Todo(models.Model):  # <- Capital "T"
    title = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField()
    completed = models.BooleanField(default=False)

    def __str__(self):
         return self.title if self.title else self.description
