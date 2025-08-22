from django import forms
from .models import add_coffee,update_coffee,delete_coffee
class AddCoffeeForm(forms.ModelForm):
    class Meta:
        model=add_coffee
        fields=['name', 'price', 'quantity']
class UpdateCoffeeForm(forms.ModelForm):
    class Meta:
        model=update_coffee
        fields=['name', 'old_price', 'new_price']