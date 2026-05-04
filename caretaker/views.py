from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from caretaker.models import CaretakerProfile
from notifications.signals import User

# Create your views here.
@login_required
def create_caretaker(request):
    if request.method == 'POST':
        # Handle form submission to create caretaker profile
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        id_number = request.POST.get('id_number')
        unit_id = request.POST.get('unit')
        username = first_name + id_number
        password = id_number  # You can choose a different password strategy
        
        # 1. Create user
        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone_number,
            password=password,
            role='caretaker'
        )
        
        # Create caretaker profile
        caretaker_profile = CaretakerProfile.objects.create(
            user=user,
            id_number=id_number,
            unit_id=unit_id
            )
        
        # Redirect to caretaker list or detail page after creation
        return redirect('caretaker_list')
    return render(request, 'caretaker/create_caretaker.html')