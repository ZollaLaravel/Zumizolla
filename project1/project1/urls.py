"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from mahasiswa import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Authentication URLs (login, logout, password management)
    path('accounts/', include('django.contrib.auth.urls')),
    path('mahasiswa/', include('mahasiswa.urls')),
    path('', views.dashboard, name='index'),
]
