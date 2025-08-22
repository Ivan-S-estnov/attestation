from django.core.management.base import BaseCommand
from factory.models import Product, Category

class Command(BaseCommand):
    help = 'Add products to the database'

    def handle(self, *args, **options):
        category, _ = Category.objects.get_or_create(name='компьютерная техника и электроника')

        products = [
            {'name': 'Роутер', 'price': 5900, 'category': category},
            {'name': 'Ноутбук', 'price': 53000, 'category': category},
            {'name': 'Смартфон', 'price': 25000, 'category': category},
        ]

        for product_data in products:
            product, created = Product.objects.get_or_create(**product_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully added product: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Product already exist: {product.name}'))