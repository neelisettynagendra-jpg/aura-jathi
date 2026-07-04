from django.db import models
from django.contrib.auth.models import User


# ---------------- PRODUCT ----------------
class Product(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='products/')
    size = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    price = models.IntegerField(default=599)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ---------------- ORDER ----------------
class Order(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('SHIPPED', 'Shipped'),
        ('DELIVERED', 'Delivered'),
    ]

    # 🔥 NEW: link order to user
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    total = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id}"


# ---------------- ORDER ITEM ----------------
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)

    product_name = models.CharField(max_length=200)
    price = models.IntegerField()
    qty = models.IntegerField()

    def subtotal(self):
        return self.price * self.qty

    def __str__(self):
        return f"{self.product_name} (x{self.qty})"