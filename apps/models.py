from django.db import models
from django.db.models import Model, CharField, ForeignKey
from django.db.models.fields import DecimalField, TextField, IntegerField, DateField


class Category(Model):
    name = CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Medicine(models.Model):
    name = CharField(max_length=255)
    category = ForeignKey('Category', on_delete=models.CASCADE, related_name='medicines')
    description = TextField(blank=True, null=True)
    price = DecimalField(max_digits=10, decimal_places=2)
    stock = IntegerField()
    expiry_date = DateField()

    def __str__(self):
        return self.name


class City(models.Model):
    name = CharField(max_length=100)

    def __str__(self):
        return self.name

class Supplier(models.Model):
    name = CharField(max_length=255)
    phone = CharField(max_length=20)
    city = ForeignKey(City, on_delete=models.SET_NULL, null=True, related_name='suppliers')

    def __str__(self):
        return self.name