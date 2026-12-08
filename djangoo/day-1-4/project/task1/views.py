from django.shortcuts import render

# Create your views here.
def temp1_view(request):
    return render(request,'task1/temp1.html')

def profile_view(request):

    context = {
        'student': {
        'name':'Abin',
        'age':21,
        'place':'Kochi'
    },
    'skills':['python','java','c','Sql']
    }

    return render(request,'task1/profile.html',context)

def condition_view(request):
    # context = {
    #         'student': {
    #         'name':'Abin',
    #         'age':21,
    #         'place':'Kochi'
    #     },
    #     'skills':['python','java','c','Sql']
    #     }

     context = {
        'name':'Laptop',
        'stock':5
     }

     return render(request,'task1/condition.html',context)

def loop_ex_view(request):
    vari = {
        'skills':['pyhton','java','c','sql']
    }

    return render(request,'task1/loop.html',vari)