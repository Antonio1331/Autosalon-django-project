from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField()
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="cars")

    def __str__(self):
        return f"{self.name} ({self.brand.name})"
