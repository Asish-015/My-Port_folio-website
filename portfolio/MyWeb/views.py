from django.shortcuts import render,HttpResponse,redirect
from django.contrib import messages
from MyWeb import models
from MyWeb.models import Contacts


def home(request):
    return render(request,"index.html")
def about(request):
    return render(request,"about.html")
def contacts(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        content=request.POST.get('message')
        if (len(name)>=2 and len(name)<=30):
            pass
        else:
            messages.error(request,"length of name should be gretaer than 2 & less than 30")
            return render(request,"index.html")
        if (len(email)>10 and len(email)<30):
            pass
        else:
            messages.error(request,"length of email should be greater than 10 and less than 30")
            return render(request,"index.html")
        object=models.Contacts(Name=name,Email=email,Content=content)
        object.save()
        messages.success(request,"thanks for contacting me")
    return render(request,"contact.html")
def projects(request):
    return render(request,"projects.html")
# Create your views here.
