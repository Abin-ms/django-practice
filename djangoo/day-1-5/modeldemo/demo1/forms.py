from django import forms

class demoform(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(
        widget=forms.Textarea
    )
    password = forms.CharField(
        widget=forms.PasswordInput
    )