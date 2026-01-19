from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate

from apps.accounts.models import CustomUser

# Create your views here.

def register(request):
    
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        role = request.POST.get('role')
        image = request.FILES.get('image')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('register')
        
        if CustomUser.objects.filter(username = username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')
        
        if CustomUser.objects.filter(email = email).exists():
            messages.error(request, 'Email already used')
            return redirect('register')
        
        user = CustomUser.objects.create_user(
            first_name = first_name,
            last_name = last_name,
            email = email,
            username= username,
            role = role,
            profile_img = image,
            password = confirm_password
        )
        
        messages.success(request, 'Account created successfully')
        return redirect('login')

    return render(request, 'accounts/register.html')


def user_login(request):
    if request.method == "POST":
        user_input = request.POST.get('user_input')
        password = request.POST.get('password')
        
        try:
            user_info = CustomUser.objects.get(email = user_input)
            username = user_info.username
        except:
            username = user_input
        
        user = authenticate(request, username = username, password = password)            
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successful')
            return redirect('home')
        else:
            messages.error(request, 'Username or Password is incorrect!')
            return redirect('login')    
                
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Logout Successfull')
    return redirect('login')