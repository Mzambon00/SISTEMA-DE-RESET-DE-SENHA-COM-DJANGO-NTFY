from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.utils import timezone
from datetime import timedelta
from .forms import RegisterForm, ForgotPasswordForm, ResetPasswordForm
from .utils import send_ntfy_notification, create_password_reset, verify_reset_token

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Bem-vindo, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Usuário ou senha inválidos!')
    
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cadastro realizado! Faça login.')
            return redirect('login')
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})

def home_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'accounts/home.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Logout realizado!')
    return redirect('login')

def forgot_password_view(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = User.objects.get(email=email)
                token = create_password_reset(user)
                send_ntfy_notification(email, token)
                messages.success(request, 'Notificação enviada via NTFY!')
            except User.DoesNotExist:
                messages.info(request, 'Se o email existir, receberá as instruções.')
            return redirect('password_reset_done')
    else:
        form = ForgotPasswordForm()
    
    return render(request, 'accounts/forgot_password.html', {'form': form})

def reset_password_view(request, token):
    reset = verify_reset_token(token)
    
    if not reset:
        messages.error(request, 'Link inválido!')
        return redirect('forgot_password')
    
    if timezone.now() > reset.created_at + timedelta(hours=24):
        reset.delete()
        messages.error(request, 'Link expirado!')
        return redirect('forgot_password')
    
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            reset.user.password = make_password(form.cleaned_data['password'])
            reset.user.save()
            reset.used = True
            reset.save()
            messages.success(request, 'Senha alterada com sucesso!')
            return redirect('login')
    else:
        form = ResetPasswordForm()
    
    return render(request, 'accounts/reset_password.html', {'form': form})

def password_reset_done_view(request):
    return render(request, 'accounts/password_reset_done.html')
