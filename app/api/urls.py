from django.urls import path
from .views import SignUpView, SignInView, SignOutView

app_name = "api"

urlpatterns = [
    path('sign-up', SignUpView.as_view()),
    path('sign-in', SignInView.as_view()),
    path('sign-out', SignOutView.as_view()),
]
