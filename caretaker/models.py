from django.db import models

# Create your models here.
class CaretakerProfile(models.Model):
    user = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='caretaker_profile')
    assigned_units = models.ManyToManyField('properties.Unit', blank=True, related_name='caretakers')

    def __str__(self):
        return self.user.get_full_name()