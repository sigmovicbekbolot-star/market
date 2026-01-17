from django.urls import path
from .views import CategoryListAPI, ProductListAPI, CartItemListAPI, OrderListAPI

urlpatterns = [
    path('categories/', CategoryListAPI.as_view(), name='api_categories'),
    path('products/', ProductListAPI.as_view(), name='api_products'),
    path('cart/', CartItemListAPI.as_view(), name='api_cart'),
    path('orders/', OrderListAPI.as_view(), name='api_orders'),
]
