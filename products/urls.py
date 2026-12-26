from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_page),
    path("products", views.product_page, name="product"),
    path("products/<str:name>/", views.product_detail, name="product_detail"),
    path("pandi_urls",views.Pandi.as_view(),name="pandiview")
]
