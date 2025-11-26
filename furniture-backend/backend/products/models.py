from django.db import models
from django.contrib.auth import get_user_model

user=get_user_model()

class Category(models.Model):
    name=models.CharField(max_length=100)
    slug=models.slugField(unique=True)
    def __str__(self): return self.name
class Product(models.Model):
    title=models.CharField(max_length=200)
    slug=models.SlugField(unique=True)
    description=models.TextField()
    price=models.DecimalField(max_digit=10,declimal_places=2)
    image=models.ImageField(upload_to='products/',blank=True,null=True)
    category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    stock=models.PositiveIntegerField(default=0)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):return self.title