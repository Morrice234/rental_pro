from django.shortcuts import redirect, render

from properties.models import Unit
from tenants.models import TenantProfile
from django.contrib.auth.decorators import login_required, permission_required
from django.db import transaction
from django.shortcuts import get_object_or_404
from users.models import User
from .forms import MaintenanceRequestForm
from django.contrib import messages

# Create your views here.
@login_required
def tenant_list(request):
    tenants = TenantProfile.objects.all()
    vacant_units = Unit.objects.filter(is_vacant=True)
    return render(request, 'tenants/tenant_list.html', {'tenants': tenants, 'vacant_units': vacant_units})

@login_required
def tenant_detail(request, tenant_id):
    tenant = TenantProfile.objects.get(id=tenant_id)
    return render(request, 'tenants/tenant_detail.html', {'tenant': tenant})

@login_required
@transaction.atomic
def add_tenant(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        id_number = request.POST.get('id_number')
        move_in_date = request.POST.get('move_in_date')
        unit_id = request.POST.get('unit')

        # 1. Create user
        user = User.objects.create_user(
            username=first_name + id_number,
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=id_number,
            role='tenant'
        )

        # 2. Create tenant profile (ADDED THE UNIT HERE)
        TenantProfile.objects.create(
            user=user,
            id_number=id_number,
            unit_id=unit_id,  # <--- CRITICAL: You need this to link the unit
            move_in_date=request.POST.get('move_in_date')
        )

        # 3. Update unit status
        Unit.objects.filter(id=unit_id).update(is_vacant=False)
        return redirect('tenant_list')
    
@login_required
@transaction.atomic
def delete_tenant(request, tenant_id):
    tenant = TenantProfile.objects.get(id=tenant_id)
    unit = tenant.unit
    tenant.user.delete()  # This will also delete the tenant profile due to the OneToOne relationship
    if unit:
        unit.is_vacant = True
        unit.save()
    return redirect('tenant_list')

@login_required
@transaction.atomic
def edit_tenant(request, tenant_id):
    tenant = get_object_or_404(TenantProfile, id=tenant_id)
    old_unit = tenant.unit  
    
    if request.method == 'POST':
        new_unit_id = request.POST.get('unit')
        
        # Update user fields
        user = tenant.user
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.phone_number = request.POST.get('phone_number')
        user.save()
        
        # Update profile fields
        tenant.id_number = request.POST.get('id_number')
        tenant.move_in_date = request.POST.get('move_in_date')

        # Logic for shifting units
        # Check if the unit actually changed
        if str(old_unit.id if old_unit else "") != str(new_unit_id):
            
            # 1. Vacate the old room (if they had one)
            if old_unit:
                old_unit.is_vacant = True
                old_unit.save()
            
            # 2. Occupy the new room (if one was selected)
            if new_unit_id:
                new_unit = Unit.objects.get(id=new_unit_id)
                new_unit.is_vacant = False
                new_unit.save()
                tenant.unit = new_unit # Update the relationship
            else:
                tenant.unit = None # They were moved out to no unit

        tenant.save()
        return redirect('tenant_list')
    
    return render(request, 'tenants/tenant_list.html', {'tenant': tenant})

@login_required
def submit_maintenance(request):
    tenant = get_object_or_404(TenantProfile, user=request.user)
    
    if request.method == 'POST':
        form = MaintenanceRequestForm(request.POST)
        if form.is_valid():
            maintenance_request = form.save(commit=False)
            maintenance_request.tenant = tenant
            maintenance_request.save()
            messages.success(request, "Your repair request has been submitted!")
            return redirect('tenant_dashboard')
    else:
        form = MaintenanceRequestForm()
    
    return render(request, 'tenants/maintenance_form.html', {'form': form})