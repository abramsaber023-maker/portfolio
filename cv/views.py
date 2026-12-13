from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
# Create your views here.


def index(request):
    context ={
    'c' : Certificate.objects.all(),
    'categories' : Category.objects.all(),
     }

    if request.method == "POST":
        f = Contact()
        n = request.POST.get('name')
        e = request.POST.get('email')
        s = request.POST.get('subject')
        c = request.POST.get('message')
        
        f.name = n
        f.email = e
        f.subject = s
        f.message = c
        f.save()

        messages.success(request, "تم إرسال رسالتك بنجاح!")
        return redirect("/")
    return render(request, 'pages/index.html', context)

# 

# def contact(request):
    if request.method == "POST":
        f = Contact()
        n = request.POST.get('name')
        e = request.POST.get('email')
        s = request.POST.get('subject')
        c = request.POST.get('message')

        f.name = n
        f.email = e
        f.subject = s
        f.comment = c
        f.save()

        return redirect("con")

    return render(request, 'pages/index.html')