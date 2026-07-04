from django.urls import path
from . import views

urlpatterns = [
    # ---------------- HOME ----------------
    path('', views.home, name='home'),

    # ---------------- PRODUCTS ----------------
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),

    # ---------------- CART ----------------
    path('cart/', views.cart, name='cart'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('increase/<int:product_id>/', views.increase_qty, name='increase_qty'),
    path('decrease/<int:product_id>/', views.decrease_qty, name='decrease_qty'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    # ---------------- CHECKOUT ----------------
    path('checkout/', views.checkout, name='checkout'),
    path('place-order/', views.place_order, name='place_order'),

    # ---------------- ORDERS ----------------
    path('orders/', views.order_list, name='orders'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),

    # ---------------- AUTH ----------------
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),
]