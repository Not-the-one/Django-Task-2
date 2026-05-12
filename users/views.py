from django.http import HttpResponse
from django.shortcuts import render
from users.forms import UserRegForm, UserLoginForm

def userreg(request):
    if request.method == 'GET':
        form_instance = UserRegForm()
        context = {'form': form_instance}
        return render(request, 'userreg.html', context)

def userlog(request):
    return render(request, 'userlogin.html')

def userlogout(request):
    return HttpResponse("User Logged Out Successfully")