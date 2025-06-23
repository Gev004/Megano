import json

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout


class SignUpView(APIView):
    def post(self, request):
        data = json.loads(list(request.data.keys())[0])
        name = data.get("name")
        username = data.get("username")
        password = data.get("password")
        print(name, username, password)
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
        print(username, password)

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
