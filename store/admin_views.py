"""
admin_views.py - Admin Panel views for FreshMart Grocery Store

This file handles the ADMIN-ONLY pages:
1. Admin Login - separate login page for admin
2. Admin Dashboard - view all orders and customers
3. Update Order Status - change order from Pending → Confirmed → Delivered
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Order, OrderItem


# ============================================================
# ADMIN LOGIN
# ============================================================
def admin_login(request):
    """
    Separate login page for admin.
    Only superusers (admin accounts) can access the admin panel.
    """
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:
            login(request, user)
            messages.success(request, 'Welcome to Admin Panel! 🔑')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid admin credentials ❌')

    return render(request, 'store/admin_login.html')


# ============================================================
# ADMIN DASHBOARD - View all orders and customers
# ============================================================
def admin_dashboard(request):
    """
    Main admin dashboard showing:
    - All orders with details (order ID, customer, items, total, status, date)
    - Summary statistics (total orders, pending, confirmed, delivered)
    - Customer list
    
    Only accessible to superusers.
    """
    # Check if user is admin (superuser)
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('admin_login')

    # Get all orders, newest first
    orders = Order.objects.all().order_by('-created_at').prefetch_related('items__product')

    # Get all non-admin users (customers)
    customers = User.objects.filter(is_superuser=False).order_by('-date_joined')

    # Calculate summary statistics
    total_orders = orders.count()
    pending_orders = orders.filter(status='Pending').count()
    confirmed_orders = orders.filter(status='Confirmed').count()
    delivered_orders = orders.filter(status='Delivered').count()

    # Calculate total revenue
    total_revenue = sum(order.total_amount for order in orders)

    context = {
        'orders': orders,
        'customers': customers,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'confirmed_orders': confirmed_orders,
        'delivered_orders': delivered_orders,
        'total_revenue': total_revenue,
    }
    return render(request, 'store/admin_dashboard.html', context)


# ============================================================
# UPDATE ORDER STATUS
# ============================================================
def update_order_status(request, order_id, status):
    """
    Updates the status of an order.
    Called when admin clicks status buttons on the dashboard.
    """
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('admin_login')

    order = get_object_or_404(Order, id=order_id)

    if status in ['Pending', 'Confirmed', 'Delivered']:
        order.status = status
        order.save()
        messages.success(request, f'Order {order.order_id} status updated to {status} ✅')

    return redirect('admin_dashboard')


# ============================================================
# ADMIN LOGOUT
# ============================================================
def admin_logout(request):
    """Logs out admin and redirects to admin login page"""
    logout(request)
    messages.success(request, 'Admin logged out.')
    return redirect('admin_login')
