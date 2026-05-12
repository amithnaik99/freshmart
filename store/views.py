"""
views.py - Customer-facing views for FreshMart Grocery Store

This file handles all the pages that CUSTOMERS see:
1. Home page (landing page with hero section)
2. Register & Login & Logout
3. Product listing with search
4. Cart management (add, remove, update quantity)
5. Checkout & Place order
6. Order success page
7. Contact page
"""

import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, CartItem, Order, OrderItem
from .forms import CustomerRegistrationForm, ContactForm


# ============================================================
# HOME PAGE - Landing page with hero section + login form
# ============================================================
def home(request):
    """Displays the main landing page with login form.
    GET: Shows landing page with login card
    POST: Authenticates user from the landing page login form
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}! 🛒')
            return redirect('products')
        else:
            messages.error(request, 'Invalid username or password ❌')
    return render(request, 'store/home.html')


# ============================================================
# CUSTOMER REGISTRATION
# ============================================================
def register_view(request):
    """
    Handles new customer registration.
    GET: Shows the registration form
    POST: Creates a new user account and logs them in
    """
    # If user is already logged in, redirect to home
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            # Save the new user to database
            user = form.save()
            # Automatically log in the new user
            login(request, user)
            messages.success(request, f'Welcome to FreshMart, {user.username}! 🎉')
            return redirect('home')
    else:
        form = CustomerRegistrationForm()

    return render(request, 'store/register.html', {'form': form})


# ============================================================
# CUSTOMER LOGIN
# ============================================================
def login_view(request):
    """
    Handles customer login.
    GET: Shows login form
    POST: Authenticates and logs in the user
    """
    # If user is already logged in, redirect to home
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if username and password are correct
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}! 🛒')
            # Redirect to 'next' page if provided, otherwise home
            next_page = request.GET.get('next', 'home')
            return redirect(next_page)
        else:
            messages.error(request, 'Invalid username or password ❌')

    return render(request, 'store/login.html')


# ============================================================
# LOGOUT
# ============================================================
def logout_view(request):
    """Logs out the customer and redirects to home"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# ============================================================
# PRODUCT LISTING
# ============================================================
def products(request):
    """
    Shows all products with optional search filtering.
    Search works by matching product name (case-insensitive).
    """
    search_query = request.GET.get('search', '')

    if search_query:
        # Filter products by name containing the search term
        product_list = Product.objects.filter(name__icontains=search_query)
    else:
        # Show all products
        product_list = Product.objects.all()

    # Get cart count for navbar badge
    cart_count = 0
    if request.user.is_authenticated:
        cart_count = CartItem.objects.filter(user=request.user).count()

    context = {
        'products': product_list,
        'search_query': search_query,
        'cart_count': cart_count,
    }
    return render(request, 'store/products.html', context)


# ============================================================
# ADD TO CART
# ============================================================
@login_required(login_url='login')
def add_to_cart(request, product_id):
    """
    Adds a product to the customer's cart.
    If product already in cart, increases quantity by 1.
    Requires login - redirects to login page if not logged in.
    """
    product = get_object_or_404(Product, id=product_id)

    # Check if this product is already in the user's cart
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        # Product already in cart - increase quantity
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f'{product.name} added to cart! 🛒')
    return redirect('products')


# ============================================================
# CART PAGE
# ============================================================
@login_required(login_url='login')
def cart(request):
    """
    Shows the customer's shopping cart.
    Displays all cart items with quantities and total price.
    """
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')

    # Calculate total price
    total = sum(item.get_total() for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total': total,
        'cart_count': cart_items.count(),
    }
    return render(request, 'store/cart.html', context)


# ============================================================
# UPDATE CART QUANTITY
# ============================================================
@login_required(login_url='login')
def update_cart(request, item_id, action):
    """
    Updates the quantity of a cart item.
    action='increase' → +1 quantity
    action='decrease' → -1 quantity (removes if quantity reaches 0)
    """
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)

    if action == 'increase':
        cart_item.quantity += 1
        cart_item.save()
    elif action == 'decrease':
        cart_item.quantity -= 1
        if cart_item.quantity <= 0:
            cart_item.delete()
        else:
            cart_item.save()

    return redirect('cart')


# ============================================================
# REMOVE FROM CART
# ============================================================
@login_required(login_url='login')
def remove_from_cart(request, item_id):
    """Removes an item from the customer's cart"""
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')


# ============================================================
# CHECKOUT PAGE
# ============================================================
@login_required(login_url='login')
def checkout(request):
    """
    Shows the checkout page with order summary and customer details form.
    GET: Shows form with cart items
    POST: Places the order and saves to database
    """
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')

    if not cart_items.exists():
        messages.error(request, 'Your cart is empty!')
        return redirect('products')

    total = sum(item.get_total() for item in cart_items)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()

        # Validate that all fields are filled
        if not name or not phone or not address:
            messages.error(request, 'Please fill all details!')
            return render(request, 'store/checkout.html', {
                'cart_items': cart_items,
                'total': total,
            })

        # Generate unique order ID (e.g., FM-123456)
        order_id = f"FM-{random.randint(100000, 999999)}"

        # Create the order in database
        order = Order.objects.create(
            user=request.user,
            order_id=order_id,
            name=name,
            phone=phone,
            address=address,
            total_amount=total,
            status='Pending',
        )

        # Create order items from cart items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.price,
            )

        # Clear the cart after order is placed
        cart_items.delete()

        messages.success(request, f'Order placed successfully! 🎉 Order ID: {order_id}')
        return redirect('order_success', order_id=order_id)

    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'store/checkout.html', context)


# ============================================================
# ORDER SUCCESS PAGE
# ============================================================
@login_required(login_url='login')
def order_success(request, order_id):
    """Shows order confirmation after successful checkout"""
    order = get_object_or_404(Order, order_id=order_id, user=request.user)
    order_items = order.items.all().select_related('product')

    context = {
        'order': order,
        'order_items': order_items,
    }
    return render(request, 'store/order_success.html', context)


# ============================================================
# CONTACT PAGE
# ============================================================
def contact(request):
    """
    Contact Us page with form validation.
    Shows success message on valid submission.
    """
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Message sent successfully! ✉️')
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'store/contact.html', {'form': form})
