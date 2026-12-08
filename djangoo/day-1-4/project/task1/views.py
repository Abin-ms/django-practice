from django.shortcuts import render

# Create your views here.
def temp1_view(request):
    return render(request,'task1/temp1.html')

def profile_view(request):

    context = {
        'name':'Abin',
        'age':21,
        'place':'Kochi'
    }

    return render(request,'task1/profile.html',context)