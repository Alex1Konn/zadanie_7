from rest_framework import serializers
from .models import Product, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class ProductListSerializer(serializers.ModelSerializer):
    # 1. Вложенная категория
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'stock', 'category']



class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = '__all__'  # Все поля, включая изображения и описание


    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Цена товара не может быть отрицательной.")
        return value

    def validate_name(self, value):
        if not value:
            raise serializers.ValidationError("Название товара обязательно.")
        return value