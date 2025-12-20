from django.db import migrations


def seed_products(apps, schema_editor):
    Product = apps.get_model('base', 'Product')
    products = [
        {
            "name": "Deluxe Wash & Fold",
            "description": "Next-day wash and fold with hypoallergenic detergent.",
            "price": 12.99,
            "rating": 4.7,
        },
        {
            "name": "Express Dry Cleaning",
            "description": "Same-day dry cleaning for suits and dresses.",
            "price": 18.50,
            "rating": 4.5,
        },
        {
            "name": "Sneaker Deep Clean",
            "description": "Hand-cleaned sneakers with deodorizing and protection.",
            "price": 24.00,
            "rating": 4.6,
        },
        {
            "name": "Premium Bedding Care",
            "description": "Wash, dry, and press for duvets, sheets, and pillowcases.",
            "price": 32.00,
            "rating": 4.8,
        },
        {
            "name": "Curtain Refresh",
            "description": "Steam clean and press for curtains and drapes.",
            "price": 40.00,
            "rating": 4.4,
        },
    ]
    Product.objects.bulk_create([Product(**p) for p in products])


def unseed_products(apps, schema_editor):
    Product = apps.get_model('base', 'Product')
    Product.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('base', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_products, reverse_code=unseed_products),
    ]
