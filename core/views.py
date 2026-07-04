from urllib import request

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product


def home(request):
    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(name__icontains=query).order_by('-created_at')
    else:
        products = Product.objects.all().order_by('-created_at')

    return render(request, 'core/home.html', {
        'products': products,
        'query': query
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    related_products = Product.objects.exclude(
        id=product.id
    ).order_by('-created_at')[:4]

    return render(request, "core/product_detail.html", {
        "product": product,
        "related_products": related_products,
    })

# ADD TO CART
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart
    messages.success(request, "Product added to cart successfully!")

    return redirect(request.META.get('HTTP_REFERER', '/'))


# CART PAGE
def cart(request):
    cart = request.session.get('cart', {})
    products = []

    total = 0

    for product_id, qty in cart.items():
        product = get_object_or_404(Product, id=product_id)
        product.qty = qty
        product.subtotal = qty * product.price
        total += product.subtotal
        products.append(product)

    return render(request, 'core/cart.html', {
        'products': products,
        'total': total
    })

def increase_qty(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1

    request.session['cart'] = cart
    return redirect('cart')


def decrease_qty(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] -= 1
        if cart[product_id] <= 0:
            del cart[product_id]

    request.session['cart'] = cart
    return redirect('cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    return redirect('cart')
def checkout(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, qty in cart.items():
        product = get_object_or_404(Product, id=product_id)
        product.qty = qty
        product.subtotal = qty * product.price
        total += product.subtotal
        products.append(product)

    return render(request, 'core/checkout.html', {
        'products': products,
        'total': total
    })
from .models import Order

def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'core/orders.html', {'orders': orders})
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    items = OrderItem.objects.filter(order=order)

    return render(request, 'core/order_detail.html', {
        'order': order,
        'items': items
    })