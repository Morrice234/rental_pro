from os import path
from django.urls import path
from . import views
urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('tenant/dashboard/', views.tenant_dashboard, name='tenant_dashboard'),
    path('landlord/dashboard/', views.landlord_dashboard, name='landlord_dashboard'),
    path('caretaker/dashboard/', views.caretaker_dashboard, name='caretaker_dashboard'),
    path('agent/dashboard/', views.agent_dashboard, name='agent_dashboard'),


]
