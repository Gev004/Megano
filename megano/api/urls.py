from django.urls import path
from .views import (
SignUpView,
SignInView,
SignOutView,
ProfileView,
AvatarUpdateView,
PasswordChangeView,
ProductCreateView,
ProductView ,
ProductReviewView)

app_name = "api"

urlpatterns = [
    path('sign-up', SignUpView.as_view()),
    path('sign-in', SignInView.as_view()),
    path('sign-out', SignOutView.as_view()),
    path('profile', ProfileView.as_view(), name='profile'),
    path('profile/avatar', AvatarUpdateView.as_view()),
    path('profile/password', PasswordChangeView.as_view()),
    path('product/<int:pk>', ProductView.as_view()),
    path('product/create', ProductCreateView.as_view()),
    path('product/<int:pk>/reviews', ProductReviewView.as_view()),
]
