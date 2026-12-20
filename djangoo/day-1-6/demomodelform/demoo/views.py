from django.shortcuts import render , redirect
from django.http import HttpResponse 
from .forms import demoform
from .models import post
from django.contrib import messages
# Create your views here.
def home(request):
    return HttpResponse("workingggg")
def demo_model_form_view(request):
    if request.method == 'POST':
        form = demoform(request.POST)

        if form.is_valid():
            form.save()
            # name = request.POST.get('Name')
            # email = request.POST.get('Email')

            # print(name)
            # print(email)

            messages.success(request,"Form successfully submitted.....")

            return redirect('demo_form')
        else:
            messages.error(request,"Please correct the errors")
    else:
        form = demoform()

    return render(request,'demoo/index.html',{'form':form})
def submission_succesfull_view(request):
    return HttpResponse("Form submitted succesfullly!!!!")