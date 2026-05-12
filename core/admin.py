from django.contrib import admin
from .models import Restaurant, MenuItem, Cart, Order, OrderItem


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display  = ['name', 'cuisine', 'rating', 'delivery_time', 'is_open']
    list_filter   = ['cuisine', 'is_open']
    search_fields = ['name', 'address']


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display  = ['name', 'restaurant', 'category', 'price', 'is_veg', 'is_available']
    list_filter   = ['category', 'is_veg', 'is_available', 'restaurant']
    search_fields = ['name', 'restaurant__name']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'menu_item', 'quantity', 'added_at']


class OrderItemInline(admin.TabularInline):
    model  = OrderItem
    extra  = 0
    readonly_fields = ['item_name', 'item_price', 'quantity']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ['id', 'user', 'restaurant', 'status', 'total_amount', 'created_at']
    list_filter   = ['status', 'payment_method']
    search_fields = ['user__username', 'delivery_address']
    inlines       = [OrderItemInline]
    readonly_fields = ['created_at', 'updated_at']
