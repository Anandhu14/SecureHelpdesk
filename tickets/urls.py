from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='tickets/login.html'
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.dashboard, name='dashboard'),
    path('tickets/create/', views.create_ticket, name='create_ticket'),
    path('tickets/my-tickets/', views.my_tickets, name='my_tickets'),
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),
]