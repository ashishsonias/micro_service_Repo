from django.urls import path
from .views import ProductList,Product_with_user

urlpatterns = [
    path('product/', ProductList.as_view()),
     path('products-with-users/', Product_with_user.as_view()),
]