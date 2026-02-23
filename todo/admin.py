from django.contrib import admin
from .models import Task

admin.site.register(Task)
#Now task will appear in admin dashboard