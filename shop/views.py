from django.shortcuts import render
from ollama import chat, Client
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from shop.assistant import make_get_order_detail, make_check_inventory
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
        dict_tools = {"get_order_detail":make_get_order_detail(token),
                      "check_inventory":make_check_inventory(token)}
        client = Client(host="http://host.docker.internal:11434")
        user_text = request.data.get("message")
        messages = [{"role":"user","content":user_text}]
        response = client.chat(model = "llama3.1:8b",messages = [{"role":'user',"content":message}], tools = list(dict_tools.values()))
        if response.message.tool_calls in dict_tools:
            called_tools = response.message.tool_calls
        else:
            called_tools = "Unknown tool"
        if response.message.tool_calls:
            messages.append(response.message)
            for tool in response.message.tool_calls:
                if tool.function.name in dict_tools:
                    call = dict_tools[tool.function.name](**tool.function.arguments)
                    messages.append({"role":'tool',"tool_name":tool.function.name,"content":str(call)})
            response = client.chat(model = "llama3.1:8b", messages = messages, tools = list(dict_tools.values()))

        return Response({"answer":response.message.content, "tool_calls": str(called_tools)})