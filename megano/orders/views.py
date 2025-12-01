# orders/views.py

from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer,PaymentSerializer
from basket.models import CartItem, Cart


class OrdersView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        orders = Order.objects.filter(user=request.user).prefetch_related(
            'items__product__images',
            'items__product__tags',
            'items__product__reviews'
        )

        serializer = OrderSerializer(
            orders,
            many=True,
            context={'request': request}
        )
        return Response(serializer.data)


    @transaction.atomic
    def post(self, request):
        user = request.user

        cart, _ = Cart.objects.get_or_create(user=user)

        cart_items = CartItem.objects.select_related("product").filter(cart=cart)

        if not cart_items.exists():
            return Response({"detail": "Basket is empty"}, status=400)

        order = Order.objects.create(
            user=user,
            full_name=user.get_full_name() or user.username,
            email=user.email,
            phone="",
            delivery_type="free",
            payment_type="online",
            status="accepted",
            city="",
            address="",
            total_cost=0,
        )

        total = 0

        for ci in cart_items:
            price = getattr(ci.product, "sale_price", None) or ci.product.price

            OrderItem.objects.create(
                order=order,
                product=ci.product,
                quantity=ci.quantity,
                price=price,
            )

            total += price * ci.quantity

        order.total_cost = total
        order.save()

        cart_items.delete()

        return Response({"orderId": order.id})

class OrderDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        order = get_object_or_404(
            Order.objects.prefetch_related(
                'items__product__images',
                'items__product__tags',
                'items__product__reviews',
            ),
            pk=pk,
            user=request.user,
        )

        serializer = OrderSerializer(order, context={'request': request})
        return Response(serializer.data)


    def post(self, request, pk):
        order = get_object_or_404(Order, pk=pk, user=request.user)

        data = request.data

        order.full_name = data.get('fullName', order.full_name)
        order.email = data.get('email', order.email)
        order.phone = data.get('phone', order.phone)
        order.delivery_type = data.get('deliveryType', order.delivery_type)
        order.payment_type = data.get('paymentType', order.payment_type)
        order.status = data.get('status', order.status)
        order.city = data.get('city', order.city)
        order.address = data.get('address', order.address)

        order.save()

        return Response(status=status.HTTP_200_OK)

class PaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        order = get_object_or_404(Order, pk=pk, user=request.user)

        serializer = PaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        order.status = "paid"
        order.save(update_fields=["status"])

        return Response(status=status.HTTP_200_OK)

