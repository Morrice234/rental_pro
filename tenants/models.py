from django.db import models

# Create your models here
class TenantProfile(models.Model):
    user = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='tenant_profile')
    unit = models.OneToOneField('properties.Unit', on_delete=models.CASCADE, null=True, blank=True, related_name='tenant_profile')
    move_in_date = models.DateField()
    id_number = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.unit}"

class MaintenanceRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    tenant = models.ForeignKey(TenantProfile, on_delete=models.CASCADE, related_name='maintenance_requests')
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.tenant.user.get_full_name()}"