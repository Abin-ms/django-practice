from django.shortcuts import render
from django.http import HttpResponse 

# Create your views here.
def home(request):
    return HttpResponse("Home page")

def demoview(request):
    return HttpResponse("Demo view previewwww")

def html_loading_example(request):
    return render(request,'blog/index.html')