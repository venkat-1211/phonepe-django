from django.urls import path
from . import views

urlpatterns = [
    path('test-phonepe/', views.testPhonepe, name='test-phonepe'),
    path('redirect/', views.redirect, name='redirect'),
    path('phonepeAPI/', views.phonepeAPI, name='phonepeAPI'),
]