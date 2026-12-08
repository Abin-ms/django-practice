from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def accounthome_view(request):
    return render(request,'home.html')
def login(request):
    return render(request,'login.html')

def register(request):
    return render(request,'register.html')