from django import forms

class CheckoutForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, max_value=20, initial=1)
    delivery_address = forms.CharField(max_length=255, widget=forms.Textarea(attrs={"rows": 2}))
    phone = forms.CharField(max_length=20)
