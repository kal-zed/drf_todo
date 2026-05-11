from django.db import models
# Todo
# complete the work

# Create your models here.
class Todo(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        IN_PROGRESS = 'in_progress', 'In Progress'
        COMPLETED = 'completed', 'Completed'

    title= models.CharField(max_length=100)
    description= models.TextField(null=True,blank=True)
    is_completed=models.BooleanField(default=False)
    status=models.CharField(max_length=15,choices=Status.choices,default=Status.PENDING)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title