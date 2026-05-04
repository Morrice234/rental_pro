
from django.contrib import admin
from django.urls import include, path

import users.views

urlpatterns = [
    path('', users.views.login_view, name='login'),
    path('admin/', admin.site.urls),
    path('accounts/', include('users.urls')),
    path('properties/', include('properties.urls')),
    path('tenants/', include('tenants.urls')),
    path('payments/', include('payments.urls')),
]
