from django.db import models
from django.db.models import CharField, TextField, ImageField
from django.forms import EmailField
from django.urls import reverse
# Create your models here.

class Home(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    img = models.ImageField(upload_to='media/')
    def __str__(self):
        return self.title

class Post(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    img = models.ImageField(upload_to='media/')
    def __str__(self):
        return self.title

class Comment(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    img = models.ImageField(upload_to='media/')
    def __str__(self):
        return self.content

class Product(models.Model):
    title = models.CharField(max_length=120)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    img = models.ImageField(upload_to='media/')
    slug = models.SlugField(blank=True, null=True)

    def get_absolute_url(self):
        return reverse('detail', args=[self.slug])

    def __str__(self):
        return self.title

class Order(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField()
    img = models.ImageField(upload_to='media/')
    def __str__(self):
        return self.title

class Other(models.Model):
    title = models.CharField(max_length=25)
    content = models.TextField()
    email = models.CharField(max_length=30)
    subject = models.CharField(max_length=20)
    img = models.ImageField(upload_to='media/')
    def __str__(self):
        return self.title


