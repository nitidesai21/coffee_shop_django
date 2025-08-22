from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import add_coffee,update_coffee, delete_coffee
from django.http import HttpResponse
from .forms import AddCoffeeForm
def is_superuser(user):
    return user.is_authenticated and user.is_superuser
@user_passes_test(is_superuser)
@login_required
def add_or_update_inventory(request):
    if request.method == 'POST':
        form = AddCoffeeForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Inventory item added successfully!")
    else:
        form = AddCoffeeForm()
    return render(request, 'add_item.html', {'form': form}) 
def menu(request):
    cofees= add_coffee.objects.all()
    return render(request, 'menu.html',{'coffees': cofees})
def index(request):
    return render(request, 'index.html')
@login_required
@user_passes_test(is_superuser)
def update_inventory(request, name):
    coffee_name = get_object_or_404(add_coffee, name=name)
    if request.method == 'POST':
        form = AddCoffeeForm(request.POST, instance=coffee_name)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = AddCoffeeForm(instance=coffee_name)
    return render(request, 'update_inventory.html', {'form': form,'coffee_name':name})
@login_required
@user_passes_test(is_superuser)
def delete_inventory(request, name):
    coffee_name = get_object_or_404(add_coffee, name=name)
    coffee_name.delete()
    return redirect('menu')