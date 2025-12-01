# orders/serializers.py
from rest_framework import serializers
from products.serializers import ProductCatalogSerializer
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductCatalogSerializer(read_only=True)
    count = serializers.IntegerField(source='quantity')

    class Meta:
        model = OrderItem
        fields = ['product', 'count']


class OrderSerializer(serializers.ModelSerializer):
    createdAt = serializers.DateTimeField(source='created_at', format="%Y-%m-%d %H:%M")
    products = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id', 'createdAt', 'full_name', 'email', 'phone',
            'delivery_type', 'payment_type', 'total_cost', 'status',
            'city', 'address', 'products'
        ]

    def get_products(self, obj):
        items = obj.items.select_related('product').prefetch_related(
            'product__images', 'product__tags', 'product__reviews'
        )
        result = []
        for item in items:
            product_data = ProductCatalogSerializer(item.product, context=self.context).data
            product_data['count'] = item.quantity
            result.append(product_data)
        return result

class PaymentSerializer(serializers.Serializer):
    number = serializers.CharField(max_length=19)
    name = serializers.CharField(max_length=255)
    month = serializers.CharField(max_length=2)
    year = serializers.CharField(max_length=4)
    code = serializers.CharField(max_length=4)
