from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def bookadd(request):
    return render(request, 'bookadd.html')

def booklist(request):
    return render(request, 'booklist.html')
