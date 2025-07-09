from django.db import models
from django.utils import timezone


def product_image_path(instance, filename):
    title = instance.product.title if instance.product and instance.product.title else 'unknown'
    return f"product/{title}/{filename}"


class Tag(models.Model):
    name = models.CharField(max_length=100)


class Product(models.Model):
    category = models.IntegerField()
    price = models.FloatField()
    count = models.IntegerField()
    date = models.DateTimeField(default=timezone.now)
    sale_price = models.FloatField(null=True, blank=True)
    sale_date_from = models.DateField(null=True, blank=True)
    sale_date_to = models.DateField(null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    full_description = models.TextField()
    is_banner = models.BooleanField(default=False)
    free_delivery = models.BooleanField(default=False)
    tags = models.ManyToManyField(Tag, related_name='products')
    rating = models.FloatField()



class Image(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    src = models.ImageField(upload_to=product_image_path)
    alt = models.CharField(max_length=255)



class Specification(models.Model):
    product = models.ForeignKey(Product, related_name='specifications', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=100)


class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    email = models.EmailField()
    text = models.TextField()
    rate = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
