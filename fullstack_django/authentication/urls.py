from django.contrib import admin
from django.urls import path, include
from django.urls import re_path as url
from backend_api.views import *
from rest_framework_simplejwt import views as jwt_views
from .views import *

urlpatterns = [
    path('home/', HomeView.as_view(), name='home'),
    path('logout/', LogoutView.as_view(), name='logout' ),
    path('register/', RegisterView.as_view(), name='register' ),
]

