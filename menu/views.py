from rest_framework import viewsets, filters
from .models import Restaurant, Category, MenuItem
from.serializers import RestaurantSerializer, CategorySerializer, MenuItemSerializer

class CategoryViewset(viewsets.ReadOnlyModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer

class RestaurantViewset(viewsets.ModelViewSet):
    queryset=Restaurant.objects.all()
    serializer_class=RestaurantSerializer

class MenuItemViewset(viewsets.ModelViewSet):
    serializer_class=MenuItemSerializer

    def get_queryset(self):
        queryset=MenuItem.objects.all()
        
        restaurant_id=self.kwargs.get('restaurant_pk')
        if restaurant_id:
            queryset=queryset.filter(restaurant_id=restaurant_id)

        category_id=self.request.query_params.get('category')
        if category_id:
            queryset=queryset.filter(category_id=category_id)

        available=self.request.query_params.get('available')
        if available is not None:
            queryset = queryset.filter(is_available=available.lower() in ['true', '1'])

        return queryset