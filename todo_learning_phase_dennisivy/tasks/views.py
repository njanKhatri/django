from django.shortcuts import render
from .models import *

# Create your views here.
# def index(request):
#     tasks = Task.objects.all()
#     context ={'tasks': tasks}
    


#     return render (request, 'tasks/list.html',context)

def index(request):
    var = {'name': 'John', 'age': 30}
    vars = {'var1': var}
    return render(request, 'tasks/list.html',vars)