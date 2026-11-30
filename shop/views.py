from django.shortcuts import render
from ollama import chat, Client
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
        client = Client(host="http://host.docker.internal:11434")
        user_text = request.data.get("message")
        messages = [{"role":"user","content":user_text}]

        response = client.chat(model = "llama3.1:8b",messages = [{"role":'user',"content":message}], tools = [tool])
        called_tools = response.message.tool_calls
        if response.message.tool_calls:
            messages.append(response.message)
            call = response.message.tool_calls[0]
            result = tool(**call.function.arguments)
            messages.append({"role":"tool","tool_name": call.function.name, "content":str(result)})
            called_tools = response.message.tool_calls
            response = client.chat(model = 'llama3.1:8b', messages = messages,tools = [tool])
        return Response({"answer":response.message.content, "tool_calls": str(called_tools)})