from rest_framework import serializers
from .models import Customer, OrderItem, Order
from 

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['Id','Name','Email','Address','created_at']

class OrderItemSerializer(serializers.ModelSerializer):
    per
    class Meta:
        model = OrderItem
        fields = ['Id','ProductName','AvailQuantity','Price']

class OrderSerializer(serializers.ModelSerializer):
    Customer = CustomerSerializer()
    OrderItem = OrderItemSerializer(many=True)
    class Meta:
        model = Order
        fields = ['Id','Customer','OrderItem','Quantity','OrderDate','status']
    def validate_Quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be a positive integer.")
        if value > self.instance.OrderItem.AvailQuantity:
            raise serializers.ValidationError("Quantity exceeds available stock.")
        return value