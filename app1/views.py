from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm,PasswordChangeForm
from django.contrib.auth.decorators import login_required
def create_view(request):
    form=UserCreationForm(request.POST)
    if request.method=='POST':
        if form.is_valid():
            form.save()
            res=redirect('login')
            return res
        else:
            res=render(request,'signup_temp.html',context={'form':form})
            return res
    form=UserCreationForm()
    res=render(request,'signup_temp.html',context={'form':form})
    return res
def login_view(request):
    if request.method=='POST':
        uname=request.POST.get('uname')
        password=request.POST.get('password')
        user=authenticate(request,username=uname,password=password)
        if user:
            login(request,user)
            res=redirect('home')
            return res
    res=render(request,'login_temp.html')
    return res
@login_required
def home(request):
    res=render(request,'home.html')
    return res
@login_required
def reset_pass(request):
    form=PasswordChangeForm(request.user)
    if request.method=="POST":
        form=PasswordChangeForm(data=request.POST,user=request.user)
        if form.is_valid():
            form.save()
            res=redirect('login')
            return res
    res=render(request,'reset_pass.html',context={'form':form})
    return res
    