from django import forms
from .models import FoodItem

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ["restaurant", "name", "description", "price", "image", "is_available"]
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}
