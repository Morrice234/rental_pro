from django.db import models

from rental_pro import settings

# Create your models here.
class Notification(models.Model):
    TYPES = (
        ('payment', 'Payment Received'),
        ('tenant', 'New Tenant'),
        ('maintenance', 'Maintenance'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    message = models.TextField()
    notif_type = models.CharField(max_length=20, choices=TYPES)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']