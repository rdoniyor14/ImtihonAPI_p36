from rest_framework import serializers
from rest_framework.serializers import ModelSerializer

from .models import Category,Medicine,Supplier, City

class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class MedicineSerializer(ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category'
    )

    class Meta:
        model = Medicine
        fields = ['id', 'name', 'category_id', 'description', 'price', 'stock', 'expiry_date']


class SupplierSerializer(ModelSerializer):
    city = serializers.CharField(source='city.name', read_only=True)
    city_id = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(),
        source='city',
        write_only=True
    )

    class Meta:
        model = Supplier
        fields = ['id', 'name', 'phone', 'city', 'city_id']