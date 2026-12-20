from django.shortcuts import render
from django.http import HttpResponse
from .forms import demoform
# Create your views here.
def home(request):
    return HttpResponse("workingggg")
def demo_model_form_view(request):
    form = demoform()
    return render(request,'demoo/index.html',{'form':form})
