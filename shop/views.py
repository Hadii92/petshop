from django.shortcuts import render
from rest_framework import viewsets

from shop.models import Product, Order
from shop.serializers import ProductSerializer, OrderSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    def perform_create(self, serializer):
        serializer.save(salesman = self.request.user)

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    queryset = Order.objects.all()
    def perform_create(self,serializer):
        serializer.save(customer = self.request.user)