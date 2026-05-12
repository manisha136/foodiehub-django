from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('',              views.home,          name='home'),
    path('login/',        views.login_view,    name='login'),
    path('signup/',       views.signup_view,   name='signup'),
    path('logout/',       views.logout_view,   name='logout'),

    # Restaurants
    path('restaurants/',              views.restaurants,       name='restaurants'),
    path('restaurants/<int:pk>/',     views.restaurant_detail, name='restaurant_detail'),

    # Cart
    path('cart/',                          views.cart,            name='cart'),
    path('cart/add/<int:item_id>/',        views.add_to_cart,     name='add_to_cart'),
    path('cart/remove/<int:item_id>/',     views.remove_from_cart,name='remove_from_cart'),
    path('cart/update/<int:item_id>/',     views.update_cart,     name='update_cart'),

    # Orders
    path('order/place/',              views.place_order,        name='place_order'),
    path('order/<int:pk>/confirm/',   views.order_confirmation,  name='order_confirmation'),
    path('my-orders/',                views.my_orders,           name='my_orders'),
]
