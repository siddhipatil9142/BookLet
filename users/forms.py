from django import forms
from .models import User

class SignupForm(forms.Form):
    name = forms.CharField(max_length=50)
    username = forms.CharField(max_length=30)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class EditProfileForm(forms.Form):
    name = forms.CharField(max_length=50)
    discord_id = forms.CharField(max_length=50, required=False)
    mobile = forms.CharField(max_length=15, required=False)
    profilephoto = forms.FileField(required=False)
