from django.db import models

class Task(models.Model):   #creating db table named Task
    title=models.CharField(max_length=200) #text field for task name
    completed=models.BooleanField(default=False) #false= task not completed,true=task done
    def __str__(self):  #controls how object appears in admin panel
        return self.title
