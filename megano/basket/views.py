from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from products.models import Product
from products.serializers import ProductCatalogSerializer
from .models import Cart, CartItem

SESSION_KEY = "basket"


def _get_session_basket(request) -> dict:
    return request.session.get(SESSION_KEY, {})


def _save_session_basket(request, basket: dict) -> None:
    request.session[SESSION_KEY] = basket
    request.session.modified = True


def _serialize_items(request, items):
    result = []
    for product, qty in items:
        data = ProductCatalogSerializer(product, context={'request': request}).data
        data['count'] = int(qty)
        result.append(data)
    return result


class BasketView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
            qs = (
                CartItem.objects
                .filter(cart=cart)
                .select_related('product')
                .prefetch_related('product__images', 'product__tags', 'product__reviews')
            )
            items = [(ci.product, ci.quantity) for ci in qs]
        else:
            basket = _get_session_basket(request)
            ids = [int(pid) for pid in basket.keys()]
            products = (
                Product.objects.filter(id__in=ids)
                .prefetch_related('images', 'tags', 'reviews')
            )
            items = [(p, basket.get(str(p.id), 0)) for p in products]

        return Response(_serialize_items(request, items))

    @transaction.atomic
    def post(self, request):
        product_id = request.data.get("id")
        if not product_id:
            return Response({"detail": "id is required"}, status=400)

        product = get_object_or_404(Product, id=product_id)

        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
            item, created = CartItem.objects.select_for_update().get_or_create(
                cart=cart, product=product, defaults={"quantity": 1}
            )
            if not created:
                item.quantity += 1
                item.save(update_fields=["quantity"])

            qs = (
                CartItem.objects
                .filter(cart=cart)
                .select_related('product')
                .prefetch_related('product__images', 'product__tags', 'product__reviews')
            )
            items = [(ci.product, ci.quantity) for ci in qs]

        else:
            basket = _get_session_basket(request)
            key = str(product.id)
            basket[key] = int(basket.get(key, 0)) + 1
            _save_session_basket(request, basket)

            ids = [int(pid) for pid in basket.keys()]
            products = (
                Product.objects.filter(id__in=ids)
                .prefetch_related('images', 'tags', 'reviews')
            )
            items = [(p, basket.get(str(p.id), 0)) for p in products]

        return Response(_serialize_items(request, items))

    @transaction.atomic
    def delete(self, request):
        product_id = request.data.get("id")
        if not product_id:
            return Response({"detail": "id is required"}, status=400)

        product = get_object_or_404(Product, id=product_id)

        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
            try:
                item = CartItem.objects.select_for_update().get(cart=cart, product=product)
            except CartItem.DoesNotExist:
                return Response([])

            item.quantity -= 1
            if item.quantity <= 0:
                item.delete()
            else:
                item.save(update_fields=["quantity"])

            qs = (
                CartItem.objects
                .filter(cart=cart)
                .select_related('product')
                .prefetch_related('product__images', 'product__tags', 'product__reviews')
            )
            items = [(ci.product, ci.quantity) for ci in qs]

        else:
            basket = _get_session_basket(request)
            key = str(product.id)
            qty = int(basket.get(key, 0)) - 1
            if qty <= 0:
                basket.pop(key, None)
            else:
                basket[key] = qty

            _save_session_basket(request, basket)

            ids = [int(pid) for pid in basket.keys()]
            products = (
                Product.objects.filter(id__in=ids)
                .prefetch_related('images', 'tags', 'reviews')
            )
            items = [(p, basket.get(str(p.id), 0)) for p in products]

        return Response(_serialize_items(request, items))
