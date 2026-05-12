"""
urls.py - URL routing for FreshMart store app

This file maps URLs to their corresponding views.
Each URL pattern connects a web address to a Python function.
"""

from django.urls import path
from . import views, admin_views

urlpatterns = [
    # =============================================
    # CUSTOMER PAGES
    # =============================================
    path('', views.home, name='home'),                                  # Home/Landing page
    path('register/', views.register_view, name='register'),            # Customer registration
    path('login/', views.login_view, name='login'),                     # Customer login
    path('logout/', views.logout_view, name='logout'),                  # Customer logout
    path('products/', views.products, name='products'),                 # Product listing
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),  # Add to cart
    path('cart/', views.cart, name='cart'),                              # Cart page
    path('update-cart/<int:item_id>/<str:action>/', views.update_cart, name='update_cart'),  # Update qty
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),  # Remove item
    path('checkout/', views.checkout, name='checkout'),                 # Checkout page
    path('order-success/<str:order_id>/', views.order_success, name='order_success'),  # Order confirmation
    path('contact/', views.contact, name='contact'),                    # Contact page

    # =============================================
    # ADMIN PANEL PAGES
    # =============================================
    path('admin-panel/', admin_views.admin_dashboard, name='admin_dashboard'),    # Admin dashboard
    path('admin-panel/login/', admin_views.admin_login, name='admin_login'),      # Admin login
    path('admin-panel/logout/', admin_views.admin_logout, name='admin_logout'),   # Admin logout
    path('admin-panel/update-order/<int:order_id>/<str:status>/',
         admin_views.update_order_status, name='update_order_status'),             # Update order status
]
