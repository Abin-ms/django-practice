from django import forms

class demoform(forms.Form):
    name = forms.CharField(widget=forms.Textarea(
        attrs={
            'rows':1,
            'placeholder':'Enter your name'
        }
    ))
    email = forms.EmailField(widget=forms.Textarea(
        attrs={
            'rows':1,
            'placeholder':'Enter your email id'
        }
    ))
    message = forms.CharField(
        widget=forms.Textarea(

        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput
    )