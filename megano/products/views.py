from datetime import date
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ProductSerializer, SaleProductSerializer
from .models import Product, Review, Tag


# Create your views here.

class ProductView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        product = get_object_or_404(
            Product.objects.prefetch_related(
                'images', 'tags', 'specifications', 'reviews'
            ),
            pk=pk
        )
        serializer = ProductSerializer(product, context={'request': request})
        return Response(serializer.data)


class ProductReviewView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        product = get_object_or_404(Product,pk=pk)

        data = request.data
        author = data.get("author")
        email = data.get("email")
        text = data.get("text")
        rate = data.get("rate")

        review = Review.objects.create(product=product, author=author, email=email, text=text, rate=rate)

        review.save()

        return Response({"message": "Review created successfully"})
