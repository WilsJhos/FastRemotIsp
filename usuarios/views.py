from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def vista_login(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        user = authenticate(request, username=usuario, password=clave)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Usuario o contraseña incorrectos")
            
    return render(request, 'usuarios/login.html')

def vista_logout(request):
    logout(request)
    return redirect('login')

def dashboard(request):
    return render(request, 'usuarios/dashboard.html')