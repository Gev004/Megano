from django.urls import path
from .views import *

app_name = 'catalog'

urlpatterns = [
    path("tags", TagView.as_view()),
    path('banners', BannerView.as_view()),
    path('sales',SaleProductView.as_view()),
    path('categories', CategoriesView.as_view()),
]