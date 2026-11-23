from rest_framework import serializers

from shop.models import Product, OrderItem, Order


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['salesman']



class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'
        read_only_fields = ['order','price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(read_only = True, many = True)
    class Meta:
        model = Order
        fields = ['id','customer','date','items']
        read_only_fields = ['customer','date']
