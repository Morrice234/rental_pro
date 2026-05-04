from django.db.models.signals import post_save
from django.dispatch import receiver
from tenants.models import TenantProfile
from .models import Notification
from django.contrib.auth import get_user_model

User = get_user_model()

@receiver(post_save, sender=TenantProfile)
def notify_admin_new_tenant(sender, instance, created, **kwargs):
    if created:
        # Find all admin users to notify them
        admins = User.objects.filter(role='admin')
        for admin in admins:
            Notification.objects.create(
                user=admin,
                title="New Tenant Added",
                message=f"{instance.user.get_full_name()} has moved into {instance.unit}.",
                notif_type='tenant'
            )
