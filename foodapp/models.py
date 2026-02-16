from django.contrib.auth.models import User
from django.db import models



# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Foods(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='foods')
    images=models.ImageField(upload_to='foods/',blank=True,null=True)
    is_available=models.BooleanField(default=True)
    def __str__(self):
        return self.name

class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)

class CartItem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    food=models.ForeignKey(Foods,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)