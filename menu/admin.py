from django.contrib import admin
from .models import Restaurant, FoodItem

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "phone", "is_active")
    search_fields = ("name", "address")
    list_filter = ("is_active",)

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ("name", "restaurant", "price", "is_available")
    search_fields = ("name", "restaurant__name")
    list_filter = ("is_available", "restaurant")
