from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Product, Cart, CartItem, Size, Color


# -----------------------------
# HOME PAGE
# -----------------------------
def home(request):
    query = request.GET.get("q")

    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()

    return render(
        request,
        "core/home.html",
        {
            "products": products,
            "query": query,
        },
    )


# -----------------------------
# PRODUCT DETAIL
# -----------------------------
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(
        request,
        "core/product_detail.html",
        {
            "product": product,
        },
    )


# -----------------------------
# ADD TO CART
# -----------------------------
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":

        size_id = request.POST.get("size")
        color_id = request.POST.get("color")

        if not size_id or not color_id:
            messages.error(request, "Please select Size and Color.")
            return redirect("product_detail", product_id=product.id)

        size = get_object_or_404(Size, id=size_id)
        color = get_object_or_404(Color, id=color_id)

        cart, created = Cart.objects.get_or_create(user=request.user)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            size=size,
            color=color,
        )

        if not created:
            cart_item.quantity += 1

        cart_item.save()

        messages.success(request, "Item added to cart.")

    return redirect("cart")


# -----------------------------
# CART PAGE
# -----------------------------
@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)

    items = cart.items.all()

    total = sum(item.subtotal for item in items)

    return render(
        request,
        "core/cart.html",
        {
            "items": items,
            "total": total,
        },
    )


# -----------------------------
# INCREASE QUANTITY
# -----------------------------
@login_required
def increase_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user,
    )

    item.quantity += 1
    item.save()

    return redirect("cart")


# -----------------------------
# DECREASE QUANTITY
# -----------------------------
@login_required
def decrease_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user,
    )

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect("cart")


# -----------------------------
# REMOVE ITEM
# -----------------------------
@login_required
def remove_from_cart(request, product_id):
    cart = get_object_or_404(Cart, user=request.user)

    CartItem.objects.filter(
        cart=cart,
        product_id=product_id,
    ).delete()

    return redirect("cart")