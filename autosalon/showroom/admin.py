from django.contrib import admin

from django.contrib import admin
from .models import Brand, Car

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "name")

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "year", "brand")
    list_filter = ("brand",)
