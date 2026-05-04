from django.urls import path

from . import views


urlpatterns = [
    #admin urls
    path('', views.tenant_list, name='tenant_list'),
    path('<int:tenant_id>/', views.tenant_detail, name='view_tenant'),
    path('add/', views.add_tenant, name='add_tenant'),
    path('<int:tenant_id>/delete/', views.delete_tenant, name='delete_tenant'),
    path('<int:tenant_id>/edit/', views.edit_tenant, name='edit_tenant'),
    #tenant urls
    path('maintenance/submit/', views.submit_maintenance, name='submit_maintenance'),
]