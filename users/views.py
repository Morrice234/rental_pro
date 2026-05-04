from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from tenants.models import TenantProfile
from .models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from properties.models import Property, Unit
from payments.models import Payment
from django.db.models import Sum

# Create your views here.
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        phone_number = request.POST['phone_number']
        password = request.POST['password']
        password_confirm = request.POST['password_confirm']
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('register')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match')
            return redirect('register')
        
        user = User.objects.create_user(username=username, email=email, first_name=first_name, last_name=last_name, phone_number=phone_number, password=password)
        user.save()
        messages.success(request, 'Registration successful')
        return redirect('login')

    return render(request, 'accounts/register.html')

def login_view(request):
    # 1. Redirect if already logged in
    if request.user.is_authenticated:
        role_dashboards = {
            'admin': 'admin_dashboard',
            'tenant': 'tenant_dashboard',
            'landlord': 'landlord_dashboard',
            'caretaker': 'caretaker_dashboard',
            'agent': 'agent_dashboard',
        }
        return redirect(role_dashboards.get(request.user.role, 'login'))

    if request.method == 'POST':
        # identifier can be username OR email
        identifier = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=identifier, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            
            # Map roles to their specific redirect names
            role_dashboards = {
                'admin': 'admin_dashboard',
                'tenant': 'tenant_dashboard',
                'landlord': 'landlord_dashboard',
                'caretaker': 'caretaker_dashboard',
                'agent': 'agent_dashboard',
            }
            
            target_url = role_dashboards.get(user.role, 'login')
            return redirect(target_url)
        else:
            messages.error(request, 'Invalid username/email or password')
            return redirect('login')

    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Logout successful')
    return redirect('login')

@login_required
def tenant_dashboard(request):
    # Fetch tenant-specific data
    tenant = get_object_or_404(TenantProfile, user=request.user)
    recent_payments = Payment.objects.filter(tenant=tenant).order_by('-created_at')[:5]
    context = {
        'tenant': tenant,
        'recent_payments': recent_payments,
    }
    return render(request, 'tenants/tenant_dashboard.html', context)

@login_required
def landlord_dashboard(request):
    return render(request, 'landlord_dashboard.html')

@login_required
def caretaker_dashboard(request):
    return render(request, 'caretaker_dashboard.html')

@login_required
def agent_dashboard(request):
    return render(request, 'agent_dashboard.html')

@login_required
def admin_dashboard(request):
    property_count = Property.objects.count()
    tenant_count = User.objects.filter(role='tenant').count()
    total_revenue = Payment.objects.aggregate(total_revenue=Sum('amount'))['total_revenue'] or 0
    
    #occupancy data
    vacant_units = Unit.objects.filter(is_vacant=True).count()
    occupied_units = Unit.objects.filter(is_vacant=False).count()
    
    #recent activity data
    recent_payments = Payment.objects.select_related('tenant').order_by('-created_at')[:5]
    recent_tenants = TenantProfile.objects.select_related('user').order_by('-move_in_date')[:5]

    context = {
        'property_count': property_count,
        'tenant_count': tenant_count,
        'total_revenue': total_revenue,
        'vacant_units': vacant_units,
        'occupied_units': occupied_units,
        'recent_payments': recent_payments,
        'recent_tenants': recent_tenants,
    }
    return render(request, 'admin_dashboard.html', context)