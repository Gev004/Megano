from django.urls import path
from .views import *

app_name = 'products'

urlpatterns = [
    path('product/<int:pk>', ProductView.as_view()),
    path('product/create', ProductCreateView.as_view()),
    path('product/<int:pk>/reviews', ProductReviewView.as_view()),
]