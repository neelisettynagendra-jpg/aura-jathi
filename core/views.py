from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Product, Order, OrderItem


# ---------------- HOME ----------------
def home(request):
    query = request.GET.get('q')

    products = Product.objects.all().order_by('-created_at')

    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'core/home.html', {
        'products': products,
        'query': query
    })


# ---------------- PRODUCT DETAIL ----------------
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    related_products = Product.objects.exclude(id=product.id)[:4]

    return render(request, "core/product_detail.html", {
        "product": product,
        "related_products": related_products,
    })


# ---------------- ADD TO CART (FIXED AJAX) ----------------
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)
    cart[product_id] = cart.get(product_id, 0) + 1

    request.session['cart'] = cart
    request.session.modified = True

    cart_count = sum(cart.values())

    return JsonResponse({
        "success": True,
        "message": "Added to cart",
        "cart_count": cart_count
    })


# ---------------- CART ----------------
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


# ---------------- QTY ----------------
def increase_qty(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    cart[pid] = cart.get(pid, 0) + 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def decrease_qty(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid] -= 1
        if cart[pid] <= 0:
            del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True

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

    if request.method != "POST":
        return redirect('checkout')

    if not cart:
        return redirect('cart')

    name = request.POST.get('name')
    phone = request.POST.get('phone')
    address = request.POST.get('address')
    payment_method = request.POST.get('payment_method', 'COD')

    order = Order.objects.create(
        name=name,
        phone=phone,
        address=address,
        payment_method=payment_method,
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

    request.session['cart'] = {}
    request.session.modified = True

    return render(request, 'core/order_success.html', {
        'order': order
    })


# ---------------- ORDERS ----------------
def order_list(request):
    return render(request, 'core/orders.html', {
        'orders': Order.objects.all()
    })


def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    return render(request, 'core/order_detail.html', {
        'order': order,
        'items': order.items.all()
    })


# ---------------- AUTH ----------------
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'core/login.html', {
            'error': 'Invalid credentials'
        })

    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def signup_view(request):
    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'core/signup.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'core/signup.html')