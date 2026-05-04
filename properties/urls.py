from django.urls import path
from . import views

urlpatterns = [
    path('', views.property_list, name='property_list'),
    path('add/', views.add_property, name='add_property'),
    path('<int:id>/', views.view_property, name='view_property'),
    path('<int:property_id>/add_unit/', views.add_unit, name='add_unit'),
    path('<int:id>/edit/', views.edit_property, name='edit_property'),
    path('<int:id>/delete/', views.delete_property, name='delete_property'),
    path('<int:property_id>/units/<int:unit_id>/delete/', views.delete_unit, name='delete_unit'),
    path('<int:property_id>/units/<int:unit_id>/edit/', views.edit_unit, name='edit_unit'),
]
