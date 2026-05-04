from django.urls import path
from . import views

urlpatterns = [
    path('mark-as-read/<int:id>/', views.mark_as_read, name='mark_as_read'),
]
