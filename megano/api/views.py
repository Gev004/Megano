import json

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from .serializers import ProductSerializer
from .forms import *
from .models import Product,Review


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'api/product_create.html'
    success_url = reverse_lazy('api:profile')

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

class SignUpView(APIView):
    def post(self, request):
        data = json.loads(list(request.data.keys())[0])
        name = data.get("name")
        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return Response({"error": "Missing credentials"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(username=username, password=password)
        user.first_name = name or ""
        user.save()

        return Response({"message": "User created"}, status=status.HTTP_201_CREATED)

class SignInView(APIView):
    def post(self, request):
        data = json.loads(list(request.data.keys())[0])
        username = data.get("username")
        password = data.get("password")

        user = authenticate(request=request,username=username, password=password)
        if user is not None:
            login(request, user)
            return Response({"message": "User logged in"}, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

class SignOutView(APIView):
    def get(self, request):
        logout(request)
        return Response({"message": "User logged out"}, status=status.HTTP_200_OK)



class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.profile
        return Response({
            "fullName": profile.fullname,
            "phone": profile.phone_number,
            "email": profile.email,
            "avatar": {
                "src": request.build_absolute_uri(profile.avatar.url),
                "alt": "avatar"
            } if profile.avatar else None
        })

    def post(self, request):
        profile = request.user.profile
        profile.fullname = request.data.get("fullName", profile.fullname)
        profile.phone_number = request.data.get("phone", profile.phone_number)
        profile.email = request.data.get("email", profile.email)
        profile.save()
        return Response({
            "fullName": profile.fullname,
            "phone": profile.phone_number,
            "email": profile.email,
            "avatar": {
                "src": request.build_absolute_uri(profile.avatar.url),
                "alt": "avatar"
            } if profile.avatar else None
        })

class AvatarUpdateView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        profile = request.user.profile
        if 'avatar' in request.FILES:
            profile.avatar = request.FILES['avatar']
            profile.save()
            return Response({"message": "Avatar updated"})
        return Response({"error": "No avatar provided"}, status=400)

class PasswordChangeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data
        current = data.get("currentPassword")
        new = data.get("newPassword")

        if not request.user.check_password(current):
            return Response({"error": "Current password is incorrect"}, status=400)

        request.user.set_password(new)
        request.user.save()
        update_session_auth_hash(request, request.user)

        return Response({"message": "Password changed successfully"})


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