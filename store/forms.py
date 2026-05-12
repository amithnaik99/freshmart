"""
forms.py - Form classes for FreshMart Grocery Store

This file defines Django forms used for:
1. CustomerRegistrationForm - new customer signup
2. ContactForm - contact us page
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


# ============================================================
# CUSTOMER REGISTRATION FORM
# ============================================================
class CustomerRegistrationForm(UserCreationForm):
    """
    Extends Django's built-in UserCreationForm to add an email field.
    Used on the /register/ page for new customer signups.
    """
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email',
            'class': 'form-input'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        """Add placeholder text and CSS class to all form fields"""
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'placeholder': 'Choose a username',
            'class': 'form-input'
        })
        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Create a password',
            'class': 'form-input'
        })
        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Confirm password',
            'class': 'form-input'
        })


# ============================================================
# CONTACT FORM
# ============================================================
class ContactForm(forms.Form):
    """
    Simple contact form for the Contact Us page.
    Collects name, email, and message from the user.
    """
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your Name',
            'class': 'form-input'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'Your Email',
            'class': 'form-input'
        })
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Your Message',
            'class': 'form-input',
            'rows': 4
        })
    )
