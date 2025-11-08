from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class BookModel(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    photo=models.ImageField(upload_to='bookimages')
    published_date=models.DateTimeField(auto_now_add=True)
    price=models.IntegerField()
    provider=models.ForeignKey(User,on_delete=models.CASCADE)