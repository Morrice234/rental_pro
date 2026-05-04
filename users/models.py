from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ('tenant', 'Tenant'),
        ('landlord', 'Landlord'),
        ('caretaker', 'Caretaker'),
        ('admin', 'Admin'),
        ('agent', 'Agent'),
    )
    phone_number = models.CharField(max_length=20)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='tenant')
    
    def __str__(self):
        return self.username