from django.urls import path
from .views import *

app_name = 'accounts'
urlpatterns = [
    path('sign-up', SignUpView.as_view()),
    path('sign-in', SignInView.as_view()),
    path('sign-out', SignOutView.as_view()),
    path('profile', ProfileView.as_view(), name='profile'),
    path('profile/avatar', AvatarUpdateView.as_view()),
    path('profile/password', PasswordChangeView.as_view()),
]