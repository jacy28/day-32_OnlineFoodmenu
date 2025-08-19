from django.db import models

# Create your models here.
class Restaurant(models.Model):
    name=models.CharField(max_length=200)
    location=models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class MenuItem(models.Model):
    restaurant=models.ForeignKey(Restaurant, related_name='menu_items', on_delete=models.CASCADE)
    category=models.ForeignKey(Category, related_name='menu_items', on_delete=models.SET_NULL, null=True)
    name=models.CharField(max_length=255)
    price=models.DecimalField(max_digits=6, decimal_places=2)
    is_available=models.BooleanField(default=True)

    def __str__(self):
        return self.name
    