from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter
from .views import RestaurantViewset, CategoryViewset, MenuItemViewset

router=DefaultRouter()
router.register(r'restaurants', RestaurantViewset, basename='restaurant')
router.register(r'categories', CategoryViewset, basename='category')

restaurant_router=NestedDefaultRouter(router, r'restaurants', lookup='restaurant')
restaurant_router.register(r'menu-items', MenuItemViewset, basename='restaurant-menu-items')

urlpatterns=[
    path('', include(router.urls)),
    path('', include(restaurant_router.urls)),
]