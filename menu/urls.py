from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("restaurants/", views.restaurant_list, name="restaurant_list"),
    path("restaurants/<int:pk>/", views.restaurant_detail, name="restaurant_detail"),
    path("food/<int:pk>/", views.food_detail, name="food_detail"),
    path("food/add/", views.food_create, name="food_create"),
    path("food/<int:pk>/edit/", views.food_update, name="food_update"),
    path("food/<int:pk>/delete/", views.food_delete, name="food_delete"),
]
