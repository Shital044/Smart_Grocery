"""
URL configuration for Smart_Grocery_Waste_Tracker project.
"""

from django.urls import path, include
from . import views  # project/views.py (static pages)

urlpatterns = [
    # Root → index page
    path('', views.index, name='home'),

    # Static / simple pages (handled by project/views.py)
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('howitworks', views.howitworks, name='howitworks'),
    path('functionality/', views.functionality, name='functionality'),

    # Include users app urls
    path('', include('users.urls')),
]
