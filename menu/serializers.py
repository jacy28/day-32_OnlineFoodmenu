from rest_framework import serializers
from .models import Restaurant, Category, MenuItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['id', 'name']

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model=MenuItem
        fields=['id', 'name', 'price', 'is_available', 'restaurant']

class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model=Restaurant
        fields=['id', 'name', 'location']

        