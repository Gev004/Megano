from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.db import transaction

from products.models import Product
from products.serializers import ProductCatalogSerializer
from .models import Cart, CartItem


class BasketView(APIView):
    permission_classes = [IsAuthenticated]

    def _get_cart(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart

    def get(self, request):
        cart = self._get_cart(request)
        items = cart.items.select_related("product").prefetch_related("product__images", "product__tags", "product__reviews")

        results = []
        for item in items:
            ser = ProductCatalogSerializer(
                item.product,
                context={"request": request}
            ).data
            ser["count"] = item.quantity
            results.append(ser)

        return Response(results)

    @transaction.atomic
    def post(self, request):
        product_id = request.data.get("id")
        if not product_id:
            return Response({"detail": "id is required"}, status=400)

        cart = self._get_cart(request)
        product = get_object_or_404(Product, id=product_id)

        item, created = CartItem.objects.select_for_update().get_or_create(
            cart=cart,
            product=product,
            defaults={"quantity": 1},
        )
        if not created:
            item.quantity += 1
            item.save(update_fields=["quantity"])

        ser = ProductCatalogSerializer(product, context={"request": request}).data
        ser["count"] = item.quantity
        return Response([ser])

    @transaction.atomic
    def delete(self, request):
        product_id = request.data.get("id")

        cart = self._get_cart(request)
        item = get_object_or_404(
            CartItem.objects.select_for_update(),
            cart=cart,
            product_id=product_id,
        )

        item.quantity -= 1
        if item.quantity <= 0:
            item.delete()
            return Response([])

        item.save(update_fields=["quantity"])

        ser = ProductCatalogSerializer(item.product, context={"request": request}).data
        ser["count"] = item.quantity
        return Response([ser])
