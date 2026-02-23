from django.shortcuts import render
from django.http import HttpResponse
from todo.models import Task

def home(request):
    tasks=Task.objects.all()
    return render(request,'home.html',{'tasks':tasks})
