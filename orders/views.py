from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from menu.models import FoodItem
from .forms import CheckoutForm
from .models import Order, OrderItem

@login_required
def checkout(request, food_id):
    food = get_object_or_404(FoodItem, pk=food_id, is_available=True)
    form = CheckoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            order = Order.objects.create(
                customer=request.user,
                delivery_address=form.cleaned_data["delivery_address"],
                phone=form.cleaned_data["phone"],
            )
            OrderItem.objects.create(
                order=order,
                food_item=food,
                quantity=form.cleaned_data["quantity"],
                unit_price=food.price,
            )
        messages.success(request, f"Your order #{order.pk} has been placed.")
        return redirect("order_detail", pk=order.pk)
    return render(request, "orders/checkout.html", {"form": form, "food": food})

@login_required
def order_history(request):
    orders = Order.objects.filter(customer=request.user).prefetch_related("items__food_item")
    return render(request, "orders/order_history.html", {"orders": orders})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related("items__food_item"), pk=pk, customer=request.user)
    return render(request, "orders/order_detail.html", {"order": order})
