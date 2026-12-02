from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from .models import User

def Login(request):

    if request.user.is_authenticated:
        return redirect('allproducts')
    
    context = {"error":""}
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username = username, password = password)
        print(user)
        if user is not None:
            login(request,user)
            return redirect('allproducts')
        else:
            context['error'] = 'Invalid username or password.'
            return render(request, 'authentication_templates/login.html', context)
    return render(request,"authentication_templates/login.html",context)



def Signup(request):
    context = {'error': ''}
    if request.method == "POST":
        user_check = User.objects.filter(username = request.POST["username"])
        print(user_check)
        if len(user_check) > 0:
            context = {
                "error":"User Already Exist"
            }
            return render(request,"authentication_templates/signup.html",context)
        else:
            new_user = User(username = request.POST["username"],first_name = request.POST["first_name"],last_name=request.POST["last_name"],email=request.POST["email"],age = request.POST["age"],role=request.POST["role"])
            new_user.set_password(request.POST["password"])
            new_user.save()
            return redirect("/")
    return render(request,'authentication_templates/signup.html',context)


def Logout(request):
    logout(request)
    return redirect("login")