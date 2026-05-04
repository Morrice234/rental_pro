from django.contrib import admin

from properties.models import Unit, Property

# Register your models here.
admin.site.register(Property)
admin.site.register(Unit)