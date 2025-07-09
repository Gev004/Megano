from datetime import date
from django.core.paginator import Paginator
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from products.models import Tag, Product
from products.serializers import ProductSerializer, SaleProductSerializer



class TagView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        category_id = request.query_params.get('category')

        tags_qs = Tag.objects.all()
        if category_id:
            tags_qs = tags_qs.filter(product__category=category_id)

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


