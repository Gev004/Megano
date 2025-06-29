from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

def profile_avatar_dir_path(instance, filename):
    username = instance.user.username if instance.user else 'unknown'
    return f"profile/{username}/{filename}"

def product_image_path(instance, filename):
    title = instance.product.title if instance.product and instance.product.title else 'unknown'
    return f"product/{title}/{filename}"

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to=profile_avatar_dir_path, null=True, blank=True)
    fullname = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=120)
    email = models.EmailField()


class Product(models.Model):
    category = models.IntegerField()
    price = models.FloatField()
    count = models.IntegerField()
    date = models.DateTimeField(default=timezone.now)
    title = models.CharField(max_length=255)
    description = models.TextField()
    full_description = models.TextField()
    free_delivery = models.BooleanField(default=False)
    rating = models.FloatField()



class Image(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    src = models.ImageField(upload_to=product_image_path)
    alt = models.CharField(max_length=255)



class Specification(models.Model):
    product = models.ForeignKey(Product, related_name='specifications', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=100)


class Tag(models.Model):
    product = models.ForeignKey(Product, related_name='tags', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)


class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    email = models.EmailField()
    text = models.TextField()
    rate = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

