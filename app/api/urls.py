from django.urls import path
from .views import SignUpView, SignInView, SignOutView, ProfileView, AvatarUpdateView,PasswordChangeView

app_name = "api"

urlpatterns = [
    path('sign-up', SignUpView.as_view()),
    path('sign-in', SignInView.as_view()),
    path('sign-out', SignOutView.as_view()),
    path('profile', ProfileView.as_view()),
    path('profile/avatar', AvatarUpdateView.as_view()),
    path('profile/password', PasswordChangeView.as_view()),
]
