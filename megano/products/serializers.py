from rest_framework import serializers
from .models import *


class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['src','alt']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id','name']


class SpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Specification
        fields = ['name','value']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['author','email','text','rate','date']

class ProductSerializer(serializers.ModelSerializer):
    images = ImageSerializer(many=True, read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    specifications = SpecificationSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    fullDescription = serializers.CharField(source='full_description')
    freeDelivery = serializers.BooleanField(source='free_delivery')

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'price', 'count', 'date',
            'title', 'description', 'fullDescription',
            'freeDelivery', 'images', 'tags',
            'specifications', 'reviews', 'rating'
        ]

class SaleProductSerializer(serializers.ModelSerializer):
    salePrice = serializers.FloatField(source='sale_price')
    dateFrom = serializers.DateField(source='sale_date_from')
    dateTo = serializers.DateField(source='sale_date_to')
    images = ImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'price', 'salePrice', 'dateFrom', 'dateTo', 'title', 'images']


class ProductCatalogSerializer(serializers.ModelSerializer):
    images = ImageSerializer(many=True, read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    freeDelivery = serializers.BooleanField(source='free_delivery')
    reviews = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'price', 'count', 'date', 'title',
            'description', 'freeDelivery', 'images', 'tags',
            'reviews', 'rating'
        ]

    def get_reviews(self, obj):
        return obj.reviews.count()