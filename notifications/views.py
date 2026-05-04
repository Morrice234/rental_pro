from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from notifications.models import Notification, render

# Create your views here.
def mark_as_read(request, id):
    notification = get_object_or_404(Notification, id=id, recipient=request.user)
    notification.is_read = True
    notification.save()
    return JsonResponse({'status': 'ok'})