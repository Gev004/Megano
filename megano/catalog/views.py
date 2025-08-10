from datetime import date
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from products.models import Tag, Product
from products.serializers import ProductSerializer, SaleProductSerializer, ProductCatalogSerializer



class TagView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        category_id = request.query_params.get('category')

        tags_qs = Tag.objects.all()
        if category_id:
            tags_qs = tags_qs.filter(products__category=category_id)

        tags = tags_qs.values("id","name").distinct()
        return Response(list(tags))


class BannerView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        banner = Product.objects.prefetch_related(
            'images', 'tags', 'specifications', 'reviews'
        ).filter(is_banner=True)

        serializer = ProductSerializer(banner,many=True, context={'request': request})
        return Response(serializer.data)

class SaleProductView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        current_page = int(request.GET.get("currentPage", 1))
        today = date.today()

        sales = Product.objects.filter(
            sale_price__isnull=False,
            sale_date_from__lte=today,
            sale_date_to__gte=today
        ).prefetch_related('images')

        paginator = Paginator(sales, 10)
        page = paginator.get_page(current_page)
        serializer = SaleProductSerializer(page.object_list, many=True, context={'request': request})

        return Response({
            "items": serializer.data,
            "currentPage": current_page,
            "lastPage": paginator.num_pages
        })

class CategoriesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        products = Product.objects.prefetch_related('images')
        result = []

        for product in products:
            image = product.images.first()
            product_data = {
                "id": product.id,
                "title": product.title,
                "image": {
                    "src": image.src.url if image else None,
                    "alt": image.alt if image else ""
                },
                "subcategories": []
            }

            sub_products = Product.objects.filter(title=product.title).exclude(id=product.id).prefetch_related('images')
            for sub in sub_products:
                sub_img = sub.images.first()
                product_data["subcategories"].append({
                    "id": sub.id,
                    "title": sub.title,
                    "image": {
                        "src": sub_img.src.url if sub_img else None,
                        "alt": sub_img.alt if sub_img else ""
                    }
                })

            result.append(product_data)

        return Response(result)


class CatalogView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = request.query_params

        min_price = float(data.get("filter[minPrice]"))
        max_price = float(data.get("filter[maxPrice]"))
        delivery = data.get("filter[freeDelivery]", "false") == "true"
        available = data.get("filter[available]", "false") == "true"
        current_page = int(data.get("currentPage", 1))
        sort = data.get("sort", "date")
        sort_type = data.get("sortType", "dec")
        limit = int(data.get("limit", 20))
        tags = data.getlist("tags[]")

        queryset = Product.objects.prefetch_related('images', 'tags', 'reviews').all()

        queryset = queryset.filter(price__gte=min_price, price__lte=max_price)
        if delivery:
            queryset = queryset.filter(free_delivery=True)
        if available:
            queryset = queryset.filter(count__gt=0)
        if tags:
            queryset = queryset.filter(tags__id__in=tags).distinct()

        if sort_type == "dec":
            sort = f"-{sort}"
        queryset = queryset.order_by(sort)

        paginator = Paginator(queryset, limit)
        page = paginator.get_page(current_page)

        serializer = ProductCatalogSerializer(page.object_list, many=True)

        return Response({
            "items": serializer.data,
            "currentPage": current_page,
            "lastPage": paginator.num_pages
        })


class PopularProductCatalogView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        products = Product.objects.prefetch_related(
            'images', 'tags', 'reviews'
        ).filter(rating__gt=3)

        serializer = ProductCatalogSerializer(products, many=True, context={'request': request})
        return Response(serializer.data)


class LimitedProductCatalogView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        products = Product.objects.prefetch_related(
            'images', 'tags', 'reviews'
        ).filter(count__lt=4)

        serializer = ProductCatalogSerializer(products, many=True, context={'request': request})
        return Response(serializer.data)