from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Product, Order, OrderItem


# ---------------- HOME ----------------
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


# ---------------- PRODUCT DETAIL ----------------
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    related_products = Product.objects.exclude(
        id=product.id
    ).order_by('-created_at')[:4]

    return render(request, "core/product_detail.html", {
        "product": product,
        "related_products": related_products,
    })


# ---------------- CART ----------------
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart

    return JsonResponse({
        "success": True,
        "message": "Product added to cart successfully!"
    })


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


# ---------------- CHECKOUT ----------------
@login_required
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


# ---------------- PLACE ORDER ----------------
@login_required
def place_order(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart')

    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        order = Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            total=0
        )

        total = 0

        for product_id, qty in cart.items():
            product = get_object_or_404(Product, id=product_id)

            OrderItem.objects.create(
                order=order,
                product_name=product.name,
                price=product.price,
                qty=qty
            )

            total += product.price * qty

        order.total = total
        order.save()

        # clear cart
        request.session['cart'] = {}

        return render(request, 'core/order_success.html', {
            'order': order
        })

    return redirect('checkout')


# ---------------- ORDERS ----------------
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')

    return render(request, 'core/orders.html', {
        'orders': orders
    })


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    items = OrderItem.objects.filter(order=order)

    return render(request, 'core/order_detail.html', {
        'order': order,
        'items': items
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'core/login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')

from django.contrib.auth.models import User


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # check if user exists
        if User.objects.filter(username=username).exists():
            return render(request, 'core/signup.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.save()

        return redirect('login')

    return render(request, 'core/signup.html')