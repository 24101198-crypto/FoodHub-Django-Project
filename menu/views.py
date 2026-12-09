from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, render, redirect
from .models import Restaurant, FoodItem
from .forms import FoodItemForm

def home(request):
    restaurants = Restaurant.objects.filter(is_active=True)[:6]
    popular_items = FoodItem.objects.filter(is_available=True, restaurant__is_active=True)[:8]
    return render(request, "menu/home.html", {"restaurants": restaurants, "popular_items": popular_items})

def restaurant_list(request):
    restaurants = Restaurant.objects.filter(is_active=True)
    return render(request, "menu/restaurant_list.html", {"restaurants": restaurants})

def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk, is_active=True)
    items = restaurant.food_items.filter(is_available=True)
    return render(request, "menu/restaurant_detail.html", {"restaurant": restaurant, "items": items})

def food_detail(request, pk):
    item = get_object_or_404(FoodItem, pk=pk, is_available=True)
    return render(request, "menu/food_detail.html", {"item": item})

@staff_member_required
def food_create(request):
    form = FoodItemForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Food item created successfully.")
        return redirect("restaurant_list")
    return render(request, "menu/food_form.html", {"form": form, "title": "Add food item"})

@staff_member_required
def food_update(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)
    form = FoodItemForm(request.POST or None, request.FILES or None, instance=item)
    if form.is_valid():
        form.save()
        messages.success(request, "Food item updated successfully.")
        return redirect("food_detail", pk=item.pk)
    return render(request, "menu/food_form.html", {"form": form, "title": "Update food item"})

@staff_member_required
def food_delete(request, pk):
    item = get_object_or_404(FoodItem, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Food item deleted.")
        return redirect("restaurant_list")
    return render(request, "menu/food_confirm_delete.html", {"item": item})
