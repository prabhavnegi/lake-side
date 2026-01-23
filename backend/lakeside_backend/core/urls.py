from . import views
from django.urls import path

urlpatterns = [
    path('function', views.test_view)
]