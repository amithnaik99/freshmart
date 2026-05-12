"""
models.py - Database models for FreshMart Grocery Store

This file defines all the database tables used in the project:
1. Product - stores grocery items (name, price, image, etc.)
2. CartItem - stores items added to cart by each customer
3. Order - stores order details (customer info, total, status)
4. OrderItem - stores individual items inside each order
"""

from django.db import models
from django.contrib.auth.models import User


# ============================================================
# PRODUCT MODEL - stores all grocery products
# ============================================================
class Product(models.Model):
    """
    Represents a grocery product in the store.
    Each product has a name, price, unit (kg/pack/etc), image filename,
    and a category for grouping.
    """

    # Category choices for grouping products
    CATEGORY_CHOICES = [
        ('Fruits', 'Fruits'),
        ('Vegetables', 'Vegetables'),
        ('Dairy', 'Dairy'),
        ('Grocery', 'Grocery'),
        ('Snacks', 'Snacks'),
        ('Spices', 'Spices'),
    ]

    name = models.CharField(max_length=100)          # Product name (e.g., "Apple")
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price in ₹
    unit = models.CharField(max_length=20)            # Unit like "kg", "pack", "dozen"
    image = models.CharField(max_length=200)          # Image filename (e.g., "apple.jpeg")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Grocery')

    def __str__(self):
        """Shows product name and price in admin panel"""
        return f"{self.name} - ₹{self.price}/{self.unit}"


# ============================================================
# CART ITEM MODEL - stores items in customer's cart
# ============================================================
class CartItem(models.Model):
    """
    Represents an item in a customer's shopping cart.
    Links a user to a product with a quantity.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)      # Which customer
    product = models.ForeignKey(Product, on_delete=models.CASCADE) # Which product
    quantity = models.PositiveIntegerField(default=1)               # How many

    def __str__(self):
        return f"{self.user.username} - {self.product.name} x {self.quantity}"

    def get_total(self):
        """Calculate total price for this cart item"""
        return self.product.price * self.quantity


# ============================================================
# ORDER MODEL - stores placed orders
# ============================================================
class Order(models.Model):
    """
    Represents a customer's order.
    Contains customer details, total amount, and order status.
    """

    # Status choices for order tracking
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Delivered', 'Delivered'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)    # Which customer placed the order
    order_id = models.CharField(max_length=20, unique=True)     # Unique ID like "FM-123456"
    name = models.CharField(max_length=100)                      # Customer's full name
    phone = models.CharField(max_length=15)                      # Customer's phone number
    address = models.TextField()                                  # Delivery address
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)  # Total order amount
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)         # When order was placed

    def __str__(self):
        return f"Order {self.order_id} by {self.name}"


# ============================================================
# ORDER ITEM MODEL - stores individual items in an order
# ============================================================
class OrderItem(models.Model):
    """
    Represents a single product inside an order.
    Stores the price at time of purchase (in case price changes later).
    """
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price at time of purchase

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def get_total(self):
        """Calculate total price for this order item"""
        return self.price * self.quantity
