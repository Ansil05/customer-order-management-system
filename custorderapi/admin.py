from django.contrib import admin
from .models import Customer, OrderItem, Order

# Register your models here.
admin.site.register(Customer)
admin.site.register(OrderItem)  
admin.site.register(Order)
