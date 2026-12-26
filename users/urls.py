from django.contrib import admin
from django.urls import path
from . import views
from users.views import users_page
urlpatterns = [
    path("", views.users_page,name="users")
   


]