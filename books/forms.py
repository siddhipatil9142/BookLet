from django import forms
from .models import Book

class BookForm(forms.Form):
    title = forms.CharField(max_length=100)
    author = forms.CharField(max_length=50)
    category = forms.CharField(max_length=50)
    other_category = forms.CharField(max_length=50, required=False)
    genre = forms.CharField(max_length=50)
    other_genre = forms.CharField(max_length=50, required=False)
    condition = forms.ChoiceField(choices=[('New','New'),('Used','Used'),('Partially Used','Partially Used')])
    price = forms.FloatField()
    quantity = forms.IntegerField(min_value=1)
    image = forms.FileField(required=False)

