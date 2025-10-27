from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('realtime/', views.realtime, name='realtime'),
    path('history/', views.history, name='history'),
]
