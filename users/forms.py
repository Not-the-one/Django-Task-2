from django import forms

class UserRegForm(forms.Form):
    name = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()
    phone = forms.IntegerField()
    g_choices = (('male','Male'),('female','Female'))
    gender = forms.ChoiceField(choices=g_choices, widget=forms.RadioSelect)

class UserLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)