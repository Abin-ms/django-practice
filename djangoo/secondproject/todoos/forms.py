from django import forms
from .models import Todo
class personform(forms.Form):
    name = forms.CharField(max_length=100,required=True,label='Enter your name')
    age = forms.IntegerField(label='Enter you age : ')
    job = forms.CharField(max_length=100,required=False,label='Enter your job title : ')

class TodoForm(forms.ModelForm):

    class Meta:
        model = Todo
        fields = {'title','description','done','deadline','priority'}
        widgets = {
            'deadline':forms.DateInput(attrs={'type':'date'})
        }