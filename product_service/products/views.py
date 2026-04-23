from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
import requests

class ProductList(APIView):
    def get(self, request):
        prod = Product.objects.all()
        serializer = ProductSerializer(prod, many=True)
        return Response(serializer.data)
    



class Product_with_user(APIView):
    def get(self, request):

        # products
        products = Product.objects.all()
        product_data = ProductSerializer(products, many=True).data

        try:
            response = requests.get(
                "http://127.0.0.1:8001/api/users/",
                timeout=3
            )

            if response.status_code == 200:
                users = response.json()
            else:
                users = {"error": "User service error"}

        except requests.exceptions.RequestException:
            users = {"error": "User service is down"}   # 🔥 fallback

        return Response({
            "products": product_data,
            "users": users
        })