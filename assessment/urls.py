from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('questions/', views.questions, name='questions'),
    path('result/', views.result, name='result'),
]
