from django.db import transaction
from rest_framework import serializers

from shop.models import Product, OrderItem, Order


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['salesman']



class OrderItemSerializer(serializers.ModelSerializer):
    product_title = serializers.ReadOnlyField(source = 'product.title')
    class Meta:
        model = OrderItem
        fields = '__all__'
        read_only_fields = ['order','price','product_title']
        extra_kwargs = {'quantity': {'min_value': 1}}

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer( many = True)

    class Meta:
        model = Order
        fields = ['id','customer','date','items']
        read_only_fields = ['customer','date']
    def create(self,validated_data ):
        with transaction.atomic():
            items = validated_data.pop('items')
            order = Order.objects.create(**validated_data)

            for item in items:
                if item['product'].count<item['quantity']:
                    raise serializers.ValidationError("Quantity > count")
                OrderItem.objects.create(order = order, product = item['product'],
                                         quantity = item['quantity'],
                                         price = item["product"].price)
                item['product'].count -= item['quantity']
                item['product'].save()
        return order
    def validate_items(self,value):
        if not value:
            raise serializers.ValidationError("Empty order")
        return value

