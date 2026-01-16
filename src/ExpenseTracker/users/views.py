from django.shortcuts import redirect, render

from django.views import View

from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate

from users.forms import CustomUserCreationForm


# Create your views here.

class loginView(View):
    def get(self, request):
        loginForm = AuthenticationForm()
        return render(request, 'views/login.html', {'loginForm': loginForm})
    

    def post(self, request):
        loginForm = AuthenticationForm(request=request, data=request.POST)
        if loginForm.is_valid():
            username = loginForm.cleaned_data.get('username')
            password = loginForm.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome Back, {user.first_name}!')
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password")
        else:
            messages.error(request, "Invalid username or password ")
            return render(request, 'views/login.html', {'loginForm': loginForm})




class registerView(View):

    def get(self, request):
        registerForm = CustomUserCreationForm()
        return render(request, 'views/register.html', {'registerForm': registerForm})
    

    def post(self, request):
        registerForm = CustomUserCreationForm(data=request.POST)
        if registerForm.is_valid():
            user = registerForm.save()
            user.refresh_from_db()
            login(request, user)
            messages.success(request, f'User {user.username} registered successfully')
            return redirect('login')
        
        else:
            messages.error(request, f'an error occured while trying to register user')
            return render(request, 'views/register.html', {'registerForm': registerForm})