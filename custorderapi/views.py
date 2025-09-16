from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Customer, OrderItem, Order
from .serializers import CustomerSerializer, OrderItemSerializer, OrderSerializer   

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    def perform_create(self, serializer):
        order_item = serializer.validated_data['OrderItem']
        quantity = serializer.validated_data['Quantity']
        if quantity > order_item.AvailQuantity:
            raise ValueError("Insufficient stock for the requested order item.")
        order_item.AvailQuantity -= quantity
        order_item.save()
        serializer.save()
