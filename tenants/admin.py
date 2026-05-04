from django.contrib import admin
from .models import MaintenanceRequest

@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ('title', 'tenant', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('title', 'tenant__user__first_name')