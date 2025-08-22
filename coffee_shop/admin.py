from django.contrib import admin
from .models import add_coffee,update_coffee, delete_coffee
admin.site.register(add_coffee)
admin.site.register(update_coffee)
admin.site.register(delete_coffee)