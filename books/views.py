from django.shortcuts import render, redirect
from books.forms import BookAddForm
from books.models import Books




def home(request):
    return render(request, 'home.html')

def bookadd(request):
    if request.method == 'GET':
        form_instance = BookAddForm()
        context = {'form': form_instance}
        return render(request, 'bookadd.html', context)

    if request.method == 'POST':
        form_instance = BookAddForm(request.POST, request.FILES)
        print(form_instance)
        if form_instance.is_valid():
            # data = form_instance.cleaned_data
            # t = data['title']
            # a = data['author']
            # p = data['price']
            # pg = data['pages']
            # l = data['language']
            # print(t, a, p, pg, l)
            # # save the data in db table
            # b=Books.objects.create(title=t, author=a, price=p, pages=pg, language=l)
            # b.save()
            form_instance.save()
            return redirect('books:booklist')


def booklist(request):
    if request.method == 'GET':
        b=Books.objects.all()
        context= {'books':b}
        return render(request, 'booklist.html', context)
