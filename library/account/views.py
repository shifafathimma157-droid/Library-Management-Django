from django.shortcuts import render,redirect
from django.views import View
from .forms import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
# Create your views here.

class IndexView(View):
    def get(self,request):
        return render(request,"index.html")
    
    
class SignUpView(View):
    def get(self,request):
        form=SignUpForm()
        return render(request,"signup.html",{"form":form})
    def post(self,request):
        from_data=SignUpForm(data=request.POST)
        if from_data.is_valid():
            from_data.save()
            return redirect('login')
        return render(request,"signup.html",{"form":from_data})
    

class Login(View):
    def get(self,request):
        return render(request,"login.html")  
    def post(self,request):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid(): 
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                return redirect('home')
            else:
                messages.error(request,"invalid username and password")
                return redirect('login')
        return render(request,"login.html",{"form":form_data})
    


class Logout(View):
    def get(self,request):
        logout(request)
        messages.info(request,"User Logout")
        return redirect("login")    
    