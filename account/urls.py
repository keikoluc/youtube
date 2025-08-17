from django.urls import path

from account.views import product_list, product_detail, order_list, order_detail

urlpatterns = [
    path('product_list/',product_list,name='product_list'),
    path('product_detail/<int:pk>/',product_detail,name='product_detail'),
    path('order_list/',order_list,name='order_list'),
    path('order_detail/<int:pk>/',order_detail,name='order_detail'),
]