from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from shop.assistant import make_get_order_detail
from shop.models import Product, Order
from shop.permissions import SalesmanPermission
from shop.serializers import ProductSerializer, OrderSerializer


class ProductViewSet(viewsets.ModelViewSet):
    permission_classes = [SalesmanPermission]
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    def perform_create(self, serializer):
        serializer.save(salesman = self.request.user)

class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer
    queryset = Order.objects.all()
    def perform_create(self,serializer):
        serializer.save(customer = self.request.user)
    def get_queryset(self):
        return Order.objects.select_related("customer").filter(customer = self.request.user)

class AssistantView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        message = request.data.get("message")
        token = request.headers.get("Authorization").removeprefix("Bearer ")
        tool = make_get_order_detail(token)
        return Response({"ok":True})