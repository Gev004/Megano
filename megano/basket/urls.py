from django.urls import path
from .views import *

app_name = 'basket'

urlpatterns = [
    path('basket', BasketView.as_view(), name='basket_add'),
]