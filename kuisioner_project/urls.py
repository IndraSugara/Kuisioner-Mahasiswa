"""
URL configuration for kuisioner_project project.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('kuisioner.urls')),
]
