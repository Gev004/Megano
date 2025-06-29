from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import ProductSerializer
from .forms import ProductForm, TagFormSet, ImageFormSet
from .models import Product, Review


# Create your views here.
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_create.html'
    success_url = reverse_lazy('accounts:profile')

    def get(self, request, *args, **kwargs):
        form = self.form_class()
        tag_formset = TagFormSet()
        image_formset = ImageFormSet()
        return render(request, self.template_name, {
            'form': form,
            'tag_formset': tag_formset,
            'image_formset': image_formset
        })

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        tag_formset = TagFormSet(request.POST)
        image_formset = ImageFormSet(request.POST, request.FILES)
        if form.is_valid() and tag_formset.is_valid() and image_formset.is_valid():
            product = form.save()
            tag_formset.instance = product
            tag_formset.save()
            image_formset.instance = product
            image_formset.save()
            return redirect(self.success_url)
        return render(request, self.template_name, {
            'form': form,
            'tag_formset': tag_formset,
            'image_formset': image_formset
        })


class ProductView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            product = Product.objects.prefetch_related(
                'images', 'tags', 'specifications', 'reviews'
            ).get(pk=pk)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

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