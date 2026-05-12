from django import forms
from books.models import Books

class BookAddForm(forms.ModelForm):
    # title = forms.CharField()
    # author = forms.CharField()
    # price = forms.IntegerField()
    # pages = forms.IntegerField()
    # language = forms.CharField()
    class Meta:
        model=Books
        fields= '__all__'

