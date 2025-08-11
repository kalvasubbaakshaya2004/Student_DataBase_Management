from django.shortcuts import render,redirect
from django.http import HttpResponse
from CrudApp.models import Student,Register
from CrudApp.forms import Reg,RegistrationForm
from django.contrib.auth import authenticate
def create(request):
    if request.method=="POST":
        uname=request.POST['uname']
        rnm=request.POST['rnm']
        age=request.POST['age']
        mb=request.POST['mbl']
        em=request.POST['em']
        add=request.POST['addr']
        Student.objects.create(name=uname,rollnum=rnm,age=age,mobile=mb,email=em,address=add)
        return HttpResponse("<h1>Details Submitted Successfully</h1>")
    return render(request,'create.html',{})
def read(request):
    info=Student.objects.all()
    return render(request,'read.html',{'inn':info})
# Create your views here.
def update(request,id):
    data=Student.objects.get(id=id)
    if request.method=="POST":
        data.name=request.POST['uname']
        data.rollnum=request.POST['rnm']
        data.age=request.POST['age']
        data.mobile=request.POST['mbl']
        data.email=request.POST['em']
        data.address=request.POST['addr']
        data.save()
        return redirect('/read')
    return render(request,'update.html',{'data':data})
def delete(request,id):
    ob=Student.objects.get(id=id)
    if request.method=="POST":
        ob.delete()
        return redirect('/read')
    return render(request,'delete.html',{'info':ob})
def reg(request):
    if request.method=="POST":
        form=Reg(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("<h1>Details Are Submitted Successfully</h1>")

    form=Reg()
    return render(request,'reg.html',{'info':form})
def display(request):
    data=Register.objects.all()
    return render(request,'display.html',{'info':data})
def up(request,id):
    a=Register.objects.get(id=id)
    if request.method=="POST":
        u=Reg(request.POST,instance=a)
        if u.is_valid():
            u.save()
            return redirect('/display')
    u=Reg(instance=a)
    return render(request,'up.html',{'u':u})
def de(request,id):
    d=Register.objects.get(id=id)
    if request.method=="POST":
        d.delete()
        return redirect('/display')
    return render(request,'del.html',{'d':d})
def register(request):
    form=RegistrationForm()
    if request.method=="POST":
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("<h1>Details are submitted!!!<h1>")
    return render(request,'register.html',{'form':form})
def signin(request):
    if request.method=="POST":
        username=request.POST['uname']
        password=request.POST['pswd']
        u=authenticate(username=username,password=password)
        if u:
            return HttpResponse("<h2>Authenticated User</h2>")
        else:
            return HttpResponse("<h2>Invalid Credentials</h2>")
    return render(request,'signin.html',{})



