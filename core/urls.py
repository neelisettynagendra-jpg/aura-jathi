from django.urls import path
from . import views

urlpatterns = [
    # Home
    path("", views.home, name="home"),

    # Product
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),

    # Cart
    path("cart/", views.cart_view, name="cart"),
    path("add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("remove/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),

    # Quantity
    path("increase/<int:item_id>/", views.increase_cart, name="increase_cart"),
    path("decrease/<int:item_id>/", views.decrease_cart, name="decrease_cart"),
]