"""
seed_products.py - Management command to populate the database with products

Run this command using:
    python manage.py seed_products

This will create all 30 grocery products in the database with their
names, prices, units, image filenames, and categories.
"""

from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = 'Seeds the database with all 30 FreshMart grocery products'

    def handle(self, *args, **kwargs):
        """Main function that runs when the command is executed"""

        # List of all products: (name, price, unit, image_filename, category)
        products = [
            # FRUITS
            ('Apple', 120, 'kg', 'apple.jpeg', 'Fruits'),
            ('Banana', 50, 'dozen', 'banana.jpeg', 'Fruits'),
            ('Grapes', 50, 'kg', 'grapes.jpeg', 'Fruits'),
            ('Mango', 50, 'kg', 'mango.jpeg', 'Fruits'),
            ('Watermelon', 70, 'kg', 'watermelon.jpeg', 'Fruits'),
            ('Pineapple', 40, 'piece', 'pinapple.jpeg', 'Fruits'),

            # VEGETABLES
            ('Tomato', 30, 'kg', 'tomato.jpeg', 'Vegetables'),
            ('Potato', 70, 'kg', 'potato.jpeg', 'Vegetables'),
            ('Onion', 50, 'kg', 'onion.jpeg', 'Vegetables'),
            ('Carrot', 30, 'kg', 'carrot.jpeg', 'Vegetables'),
            ('Capsicum', 65, 'kg', 'capsicum.jpeg', 'Vegetables'),
            ('Cucumber', 40, 'kg', 'cucumber.jpeg', 'Vegetables'),
            ('Cabbage', 40, 'pack', 'cabbage.jpeg', 'Vegetables'),
            ('Green Chilli', 20, 'kg', 'green chilli.jpeg', 'Vegetables'),

            # DAIRY
            ('Milk', 60, 'litre', 'milk.jpeg', 'Dairy'),
            ('Butter', 30, 'pack', 'butter.jpeg', 'Dairy'),
            ('Ice Cream', 10, 'pack', 'icecream.jpeg', 'Dairy'),

            # GROCERY STAPLES
            ('Rice', 50, 'kg', 'rice.jpeg', 'Grocery'),
            ('Wheat Flour', 68, 'pack', 'wheat.jpeg', 'Grocery'),
            ('Sugar', 55, 'kg', 'sugar.jpeg', 'Grocery'),
            ('Salt', 17, 'pack', 'salt.jpeg', 'Grocery'),
            ('Jaggery', 40, 'kg', 'jaggery.jpeg', 'Grocery'),
            ('Coffee Powder', 60, 'pack', 'coffee.jpeg', 'Grocery'),
            ('Green Gram', 120, 'kg', 'green gram.jpeg', 'Grocery'),

            # SNACKS
            ('Chips', 20, 'pack', 'chips.jpeg', 'Snacks'),
            ('Biscuit', 10, 'pack', 'biscuit.jpeg', 'Snacks'),
            ('Popcorn', 30, 'pack', 'popcorn.jpeg', 'Snacks'),

            # SPICES
            ('Chilli Powder', 350, 'kg', 'chilli.jpeg', 'Spices'),
            ('Sambar Powder', 20, 'pack', 'sambar.jpeg', 'Spices'),
            ('Fenugreek Seeds', 120, 'kg', 'fenugreek seeds.jpeg', 'Spices'),
            ('Cumin Seeds', 400, 'kg', 'cumin seeds.jpeg', 'Spices'),
            ('Badam', 750, 'kg', 'badam.jpeg', 'Spices'),
            ('Sultana Raisins', 300, 'kg', 'sultana raisins.jprg.jpeg', 'Spices'),
            ('Bengal Gram', 90, 'kg', 'bengal.jpeg', 'Grocery'),
        ]

        # Clear existing products first (to avoid duplicates on re-run)
        Product.objects.all().delete()

        # Create all products
        for name, price, unit, image, category in products:
            Product.objects.create(
                name=name,
                price=price,
                unit=unit,
                image=image,
                category=category,
            )

        self.stdout.write(
            self.style.SUCCESS(f'Successfully seeded {len(products)} products!')
        )
