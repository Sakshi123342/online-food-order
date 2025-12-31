from django.shortcuts import render,redirect#,get_object_or_404
from django.contrib.auth import authenticate,login as auth_login,logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

from django.conf import settings
from.models import Order
from django.contrib.auth.decorators import login_required
# Create your views here.
def foodie(request):
    return render(request,'foodie.html')
def index(request):
    return render(request,'index.html')

def menu(request):
    return render(request,'menu.html')

def services(request):
    return render(request,'services.html')

def aboutus(request):
    return render(request,'aboutus.html')

def contact(request):
    return render(request,'contact.html')

def contact2(request):
    return render(request,'contact2.html')

def signup(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("useremail")
        password=request.POST.get("password")
#change check if user exists 
        if User.objects.filter(username=username).exists():
           messages.error(request,"Username already exists")
           return redirect('signup')#
#cha
        user=User.objects.create_user(username=username,email=email,password=password)
        user.save()
#change
        messages.success(request,"Account Created successfully!")
        # change return redirect("login")
        return redirect("login")#index
    #return HttpResponse("saved successfully")
    return render(request,"signup.html")

def login_user(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
    #change
    
       
        user = authenticate(request,username=username,password=password)

        # if not User.objects.filter(username=username).exists():
        #    messages.warning(request,"You are not registered yet.please signup first")
        #    return redirect("login")
    
        if user is not None:
          #  login(request,user)
            auth_login(request,user)
            return redirect('index')#cha
           
        else:
            messages.error(request,"Invalid user or password.")
            return redirect("login")
    return render(request,"login.html")
    #       return   render(request,"login.html")#,{"error":"Invalid details"})
    # return render(request,"login.html")
       

def logout_user(request):
    logout(request)
    #change
    messages.success(request,"Log out successfully")
    return redirect("index")
   # return redirect('login')


def show_user(request):
    data=User.objects.all()
    return render(request,"show_user.html",{'data':data})

def update_user(request,id):
    user=User.objects.get(id=id)
    if request.method=="POST":
        user.username=request.POST.get("user_name")
        user.email=request.POST.get("user_email")
        user.save()
        return redirect("show_user")
    return render(request,'update.html',{"user":user})
def delete_user(request,id):
    user=User.objects.get(id=id)
    user.delete()
    return redirect("show_user")
    
