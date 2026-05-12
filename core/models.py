from django.db import models
from django.contrib.auth.models import User


class Restaurant(models.Model):
    CUISINE_CHOICES = [
        ('Indian', 'Indian'),
        ('Chinese', 'Chinese'),
        ('Italian', 'Italian'),
        ('Mexican', 'Mexican'),
        ('American', 'American'),
        ('Thai', 'Thai'),
        ('Japanese', 'Japanese'),
        ('Continental', 'Continental'),
    ]
    name = models.CharField(max_length=200)
    cuisine = models.CharField(max_length=100, choices=CUISINE_CHOICES)
    address = models.TextField()
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.0)
    delivery_time = models.IntegerField(default=30, help_text="Delivery time in minutes")
    image_emoji = models.CharField(max_length=10, default='🍽️')
    is_open = models.BooleanField(default=True)
    min_order = models.DecimalField(max_digits=8, decimal_places=2, default=100.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Starters', 'Starters'),
        ('Main Course', 'Main Course'),
        ('Beverages', 'Beverages'),
        ('Desserts', 'Desserts'),
        ('Breads', 'Breads'),
        ('Rice & Biryani', 'Rice & Biryani'),
        ('Snacks', 'Snacks'),
    ]
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    is_veg = models.BooleanField(default=True)
    is_available = models.BooleanField(default=True)
    image_emoji = models.CharField(max_length=10, default='🍛')

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'menu_item')

    def get_total(self):
        return self.menu_item.price * self.quantity

    def __str__(self):
        return f"{self.user.username} - {self.menu_item.name} x{self.quantity}"


class Order(models.Model):
    STATUS_CHOICES = [
        ('Placed', 'Order Placed'),
        ('Confirmed', 'Confirmed'),
        ('Preparing', 'Being Prepared'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Placed')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_address = models.TextField()
    phone_number = models.CharField(max_length=15)
    payment_method = models.CharField(max_length=50, default='Cash on Delivery')
    special_instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

    class Meta:
        ordering = ['-created_at']


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.SET_NULL, null=True)
    item_name = models.CharField(max_length=200)
    item_price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()

    def get_total(self):
        return self.item_price * self.quantity

    def __str__(self):
        return f"{self.item_name} x{self.quantity}"
