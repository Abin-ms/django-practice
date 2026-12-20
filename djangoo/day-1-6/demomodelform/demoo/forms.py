from django import forms
from .models import post

class demoform(forms.ModelForm):
    class Meta:
        model = post
        fields = [
            'Name',
            'Email'
        ]
        widgets = {
            'Name':forms.TextInput(
                attrs={
                    'placeholder':'Enter your name : '
                }
            ),
            'Email':forms.EmailInput(
                attrs={
                    'placeholder':'Enter Email Id : '
                }
            )
        }