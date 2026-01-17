from django.core.management.base import BaseCommand
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Seed database with default categories and products'

    def handle(self, *args, **kwargs):
        cat, _ = Category.objects.get_or_create(name='Default')
        products = [
            {'name': 'Product 1', 'price': 100},
            {'name': 'Product 2', 'price': 200},
            {'name': 'Product 3', 'price': 300},
        ]
        for p in products:
            Product.objects.get_or_create(name=p['name'], price=p['price'], category=cat)
        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
