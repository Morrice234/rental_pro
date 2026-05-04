from django.urls import path
from . import views

urlpatterns = [
    path('pay/', views.pay, name='pay'),
    path('payment_list/', views.payment_list, name='payment_list'),
    #path('payment/<int:pk>/', views.payment_detail, name='payment_detail'),
    path('admin_add_payment/', views.admin_add_payment, name='admin_add_payment'),
]
