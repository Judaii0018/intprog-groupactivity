from django.contrib import admin
from .models import Product  # Make sure 'Product' matches the class name in models.py

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # This tells Django what columns to show in the list
    # Replace 'name', 'price' with your actual field names from models.py
    list_display = ('name', 'price', 'stock') 
    search_fields = ('name',)