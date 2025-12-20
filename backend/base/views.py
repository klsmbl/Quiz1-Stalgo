from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer


@api_view(["GET"])
def getRoutes(request):

    routes = [
        {
            "endpoint": "/",
            "method": "GET",
            "body": None,
            "description": "API overview and available routes",
        },
        {
            "endpoint": "/products/",
            "method": "GET",
            "body": None,
            "description": "List all products",
        },
        {
            "endpoint": "/products/<str:pk>/",
            "method": "GET",
            "body": None,
            "description": "Retrieve a single product by id",
        },
    ]
    return Response(routes)


@api_view(["GET"])
def getProducts(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def getProduct(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"detail": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProductSerializer(product, many=False)
    return Response(serializer.data)
