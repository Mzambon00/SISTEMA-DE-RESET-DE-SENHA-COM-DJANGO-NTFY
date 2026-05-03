from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('reset-password-done/', views.password_reset_done_view, name='password_reset_done'),
    path('reset/<str:token>/', views.reset_password_view, name='reset_password'),
]
