from django.urls import path
from todo.views import *
app_name='XYZ'

urlpatterns=[
    path('',home,name='home')
]