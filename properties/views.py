from django.shortcuts import get_object_or_404, redirect, render

from properties import models
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def property_list(request):
    properties = models.Property.objects.all()
    return render(request, 'properties/property_list.html', {'properties': properties})

@login_required
def view_property(request, id):
    property = get_object_or_404(models.Property, id=id)
    total_units = property.units.count()
    available_units = property.units.filter(is_vacant=True).count()
    occupied_units = property.units.filter(is_vacant=False).count()
    
    context = {
        'property': property,
        'total_units': total_units,
        'available_units': available_units,
        'occupied_units': occupied_units,
    }
    return render(request, 'properties/property_detail.html', context)

@login_required
def add_property(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        location = request.POST.get('location')
        new_property = models.Property.objects.create(title=title, description=description, location=location)
        return redirect('property_list')
    return render(request, 'properties/property_list.html')

@login_required
def delete_unit(request, property_id, unit_id):
    unit = get_object_or_404(models.Unit, id=unit_id, property_id=property_id)
    unit.delete()
    return redirect('view_property', id=property_id)

@login_required
def edit_property(request, id):
    property = get_object_or_404(models.Property, id=id)
    if request.method == 'POST':
        property.title = request.POST.get('title')
        property.description = request.POST.get('description')
        property.location = request.POST.get('location')
        property.save()
        return redirect('property_list')
    return render(request, 'properties/property_list.html', {'property': property})

@login_required
def delete_property(request, id):
    property = get_object_or_404(models.Property, id=id)
    property.delete()
    return redirect('property_list')

@login_required
def add_unit(request, property_id):
    property = get_object_or_404(models.Property, id=property_id)
    if request.method == 'POST':
        unit_number = request.POST.get('unit_number')
        rent_amount = request.POST.get('rent_amount')
        unit_type = request.POST.get('unit_type')
        is_vacant = request.POST.get('is_vacant') == 'true'
        models.Unit.objects.create(property=property, unit_number=unit_number, rent_amount=rent_amount, unit_type=unit_type, is_vacant=is_vacant)
        return redirect('view_property', id=property_id)
    return render(request, 'properties/property_detail.html', {'property': property})

@login_required
def edit_unit(request, property_id, unit_id):
    unit = get_object_or_404(models.Unit, id=unit_id, property_id=property_id)
    if request.method == 'POST':
        unit.unit_number = request.POST.get('unit_number')
        unit.rent_amount = request.POST.get('rent_amount')
        unit.unit_type = request.POST.get('unit_type')
        unit.is_vacant = request.POST.get('is_vacant') == 'true'
        unit.save()
        return redirect('view_property', id=property_id)
    return render(request, 'properties/property_detail.html', {'unit': unit})