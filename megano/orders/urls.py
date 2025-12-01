from django.urls import path
from .views import *

app_name = 'orders'
urlpatterns = [
    path("orders", OrdersView.as_view()),
    path("orders/<int:pk>", OrderDetailView.as_view()),
    path("order/<int:pk>", OrderDetailView.as_view()),
    path("payment", PaymentView.as_view()),
]

