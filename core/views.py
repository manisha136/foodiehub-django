from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from decimal import Decimal
from .models import Restaurant, MenuItem, Cart, Order, OrderItem


# ─── AUTH VIEWS ────────────────────────────────────────────────────────────────

def home(request):
    """Login / Signup landing page"""
    if request.user.is_authenticated:
        return redirect('restaurants')
    return render(request, 'core/home.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}! 🎉')
            return redirect('restaurants')
        else:
            messages.error(request, 'Invalid username or password.')
    return redirect('home')


def signup_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        username   = request.POST.get('username', '').strip()
        email      = request.POST.get('email', '').strip()
        password1  = request.POST.get('password1', '')
        password2  = request.POST.get('password2', '')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken. Choose another.')
        elif len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
        else:
            user = User.objects.create_user(
                username=username, email=email,
                password=password1, first_name=first_name, last_name=last_name
            )
            login(request, user)
            messages.success(request, f'Welcome to Foodie Hub, {first_name}! 🍕')
            return redirect('restaurants')
    return redirect('home')


def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully. See you soon! 👋')
    return redirect('home')


# ─── RESTAURANT VIEWS ──────────────────────────────────────────────────────────

@login_required
def restaurants(request):
    query   = request.GET.get('q', '')
    cuisine = request.GET.get('cuisine', '')
    qs = Restaurant.objects.filter(is_open=True)
    if query:
        qs = qs.filter(Q(name__icontains=query) | Q(cuisine__icontains=query))
    if cuisine:
        qs = qs.filter(cuisine=cuisine)
    cuisines = Restaurant.objects.values_list('cuisine', flat=True).distinct()
    cart_count = Cart.objects.filter(user=request.user).count()
    return render(request, 'core/restaurants.html', {
        'restaurants': qs,
        'cuisines': cuisines,
        'query': query,
        'selected_cuisine': cuisine,
        'cart_count': cart_count,
    })


@login_required
def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    menu_items = restaurant.menu_items.filter(is_available=True)

    # Group items by category
    categories = {}
    for item in menu_items:
        categories.setdefault(item.category, []).append(item)

    # Build set of item IDs in cart for this user
    cart_items = Cart.objects.filter(user=request.user)
    cart_item_ids = {c.menu_item_id: c.quantity for c in cart_items}
    cart_count = cart_items.count()

    return render(request, 'core/restaurant_detail.html', {
        'restaurant': restaurant,
        'categories': categories,
        'cart_item_ids': cart_item_ids,
        'cart_count': cart_count,
    })


# ─── CART VIEWS ────────────────────────────────────────────────────────────────

@login_required
def add_to_cart(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(MenuItem, pk=item_id, is_available=True)
        cart_item, created = Cart.objects.get_or_create(user=request.user, menu_item=item)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        messages.success(request, f'"{item.name}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'restaurants'))


@login_required
def remove_from_cart(request, item_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(Cart, user=request.user, menu_item_id=item_id)
        cart_item.delete()
        messages.info(request, 'Item removed from cart.')
    return redirect('cart')


@login_required
def update_cart(request, item_id):
    if request.method == 'POST':
        action = request.POST.get('action')
        cart_item = get_object_or_404(Cart, user=request.user, menu_item_id=item_id)
        if action == 'increase':
            cart_item.quantity += 1
            cart_item.save()
        elif action == 'decrease':
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
            else:
                cart_item.delete()
    return redirect('cart')


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('menu_item__restaurant')
    subtotal  = sum(item.get_total() for item in cart_items)
    tax       = round(subtotal * Decimal('0.05'), 2)  # 5% GST
    delivery  = Decimal('40.00') if subtotal > 0 else Decimal('0.00')
    total     = subtotal + tax + delivery
    cart_count = cart_items.count()
    return render(request, 'core/cart.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'tax': tax,
        'delivery': delivery,
        'total': total,
        'cart_count': cart_count,
    })


# ─── ORDER VIEWS ───────────────────────────────────────────────────────────────

@login_required
def place_order(request):
    if request.method == 'POST':
        cart_items = Cart.objects.filter(user=request.user).select_related('menu_item__restaurant')
        if not cart_items.exists():
            messages.error(request, 'Your cart is empty!')
            return redirect('cart')

        delivery_address   = request.POST.get('address', '').strip()
        phone              = request.POST.get('phone', '').strip()
        payment_method     = request.POST.get('payment_method', 'Cash on Delivery')
        special_instr      = request.POST.get('special_instructions', '').strip()

        if not delivery_address or not phone:
            messages.error(request, 'Please fill in address and phone number.')
            return redirect('cart')

        subtotal = sum(item.get_total() for item in cart_items)
        tax      = round(subtotal * Decimal('0.05'), 2)
        delivery = Decimal('40.00')
        total    = subtotal + tax + delivery

        # Get restaurant from first cart item
        restaurant = cart_items.first().menu_item.restaurant

        order = Order.objects.create(
            user=request.user,
            restaurant=restaurant,
            total_amount=total,
            delivery_address=delivery_address,
            phone_number=phone,
            payment_method=payment_method,
            special_instructions=special_instr,
        )

        for ci in cart_items:
            OrderItem.objects.create(
                order=order,
                menu_item=ci.menu_item,
                item_name=ci.menu_item.name,
                item_price=ci.menu_item.price,
                quantity=ci.quantity,
            )

        # Clear cart
        cart_items.delete()

        messages.success(request, f'Order #{order.id} placed successfully! 🎊')
        return redirect('order_confirmation', pk=order.pk)

    return redirect('cart')


@login_required
def order_confirmation(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    cart_count = Cart.objects.filter(user=request.user).count()
    return render(request, 'core/order_confirmation.html', {
        'order': order,
        'cart_count': cart_count,
    })


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    cart_count = Cart.objects.filter(user=request.user).count()
    return render(request, 'core/my_orders.html', {
        'orders': orders,
        'cart_count': cart_count,
    })
