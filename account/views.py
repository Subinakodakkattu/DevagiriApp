from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from account.forms import userForm,SigninForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout

# Create your views here.
class homeview(View):
    def get(self,request):
        return render(request,"index.html")

class usersignupview(View):
    def get(self,request):
        # form=UserCreationForm()
        form=userForm()

        return render(request,"reg.html",{"form":form})
    def post(self,request):
        form_data=userForm(data=request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"sign up successfull")
            return redirect('home')
        return render(request,"reg.html",{"form":form_data})
class usersigninview(View):
    def get(self,request):
        form=SigninForm()
        return render(request,"log.html",{"form":form})
    
    def post(self,request):
        form_data=SigninForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                messages.success(request, "signin successfull!")
                return redirect('slistok')
            else:
                messages.warning(request, "invalid username/password")
                return redirect('signin')
        return render(request,"log.html",{"form":form_data})
    
class logoutview(View):
    def get(self,request):
        logout(request)
        return redirect('home')
