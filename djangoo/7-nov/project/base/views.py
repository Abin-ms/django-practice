from django.contrib import messages
from django.shortcuts import redirect, render

from .models import home as Task

# Create your views here.
def home(request):
    return render(request,'home.html')


def add(request):
    if request.method == 'POST':
        Task.objects.create(
            task=request.POST['task'],
            desc=request.POST['desc'],
        )
        messages.success(request, 'Task added successfully.')
        return redirect('homepage')

    return render(request, 'add.html')
