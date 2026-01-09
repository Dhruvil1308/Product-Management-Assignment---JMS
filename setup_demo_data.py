import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Product

def setup_test_data():
    # Create Admin
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Admin user created: admin / admin123")
    
    # Create Regular User
    if not User.objects.filter(username='user').exists():
        User.objects.create_user('user', 'user@example.com', 'user123')
        print("Regular user created: user / user123")

    # Create Sample Products
    products = [
        {"name": "iPhone 15 Pro", "price": 999.99, "stock": 15, "category": "Electronics", "is_featured": True, "description": "High-end smartphone with titanium design and advanced camera system."},
        {"name": "MacBook Air M2", "price": 1199.00, "stock": 8, "category": "Electronics", "is_featured": True, "description": "Thin and light laptop with the powerful M2 chip and Liquid Retina display."},
        {"name": "Designer Sneakers", "price": 189.99, "stock": 2, "category": "Fashion", "is_featured": False, "description": "Limited edition premium leather sneakers with ergonomic support."},
        {"name": "AirPods Max", "price": 549.00, "stock": 20, "category": "Electronics", "is_featured": False, "description": "Over-ear headphones with high-fidelity audio and active noise cancellation."},
        {"name": "Modern Desk Lamp", "price": 45.00, "stock": 50, "category": "Home", "is_featured": True, "description": "Sleek LED desk lamp with adjustable brightness and wireless charging."},
        {"name": "Gourmet Coffee Kit", "price": 85.00, "stock": 1, "category": "Other", "is_featured": False, "description": "Barista-grade coffee kit with organic beans and ceramic dripper."}
    ]

    for p in products:
        if not Product.objects.filter(name=p['name']).exists():
            Product.objects.create(**p)
            print(f"Product created: {p['name']}")

if __name__ == '__main__':
    setup_test_data()
