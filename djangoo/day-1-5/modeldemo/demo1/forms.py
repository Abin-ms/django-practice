from django import forms

class demoform(forms.Form):
    name = forms.CharField(widget=forms.TextInput(
        attrs={
            'rows':1,
            'placeholder':'Enter your name'
        }
    ))
    email = forms.EmailField(widget=forms.EmailInput(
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