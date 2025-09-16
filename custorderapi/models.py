from django.db import models
from datetime import date
# Create your models here.
class Customer(models.Model):
    'customer db model'
    Id = models.AutoField(primary_key=True)
    Name = models.CharField(blank=False,max_length=100)
    Email = models.EmailField(unique=True,blank=False)
    Address = models.CharField(blank = False,max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Name

class OrderItem(models.Model):
    'orderitem db model'
    Id = models.AutoField(primary_key=True)
    ProductName = models.CharField(blank= False,max_length=100) 
    AvailQuantity = models.PositiveIntegerField(default=0)
    Price = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return f"{self.ProductName} (Price{self.Price})"

class Order(models.Model):
    'order db model'
    STATUS_CHOICES = [
    ('PENDING', 'Pending'),
    ('SHIPPED', 'Shipped'),
    ('DELIVERED', 'Delivered'),
    ('CANCELLED', 'Cancelled'),
]
    Id = models.AutoField(primary_key=True)
    Customer = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name = "orders")
    OrderItem = models.ManyToManyField(OrderItem,related_name="item")
    Quantity = models.PositiveIntegerField(default=1)
    OrderDate = models.DateField(default=date.today)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='PENDING')
    
    def __str__(self):
        return f"Order {self.Id} by {self.Customer.Name}"