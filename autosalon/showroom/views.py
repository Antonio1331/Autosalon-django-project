from django.shortcuts import render
from .models import Brand, Car

def brand_list(request):
    brands = Brand.objects.all()
    return render(request, "brands.html", {"brands": brands})


def car_list(request):
    cars = Car.objects.all()
    return render(request, "cars.html", {"cars": cars})
