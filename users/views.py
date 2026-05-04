from django.http import HttpResponse
from django.shortcuts import render

def userreg(request):
    return render(request, 'userlogin.html')

def userlog(request):
    return render(request, 'userlogin.html')

def userlogout(request):
    return HttpResponse("User Logged Out Successfully")