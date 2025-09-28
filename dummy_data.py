import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'booklet_project.settings')
django.setup()

from users.models import User
from books.models import Book

# Create dummy users
if User.objects.count() == 0:
    u1 = User.objects.create(name='Alice', username='alice', email='alice@mail.com', password='password123')
    u2 = User.objects.create(name='Bob', username='bob', email='bob@mail.com', password='password123')
    print("Dummy users created!")

# Create dummy books
categories = ['education', 'entertainment', 'novels', 'comics']
genres = ['fiction', 'nonfiction', 'biography', 'history']

if Book.objects.count() == 0:
    for i in range(5):
        owner = random.choice(User.objects.all())
        Book.objects.create(
            title=f"Book {i+1}",
            author=f"Author {i+1}",
            category=random.choice(categories),
            genre=random.choice(genres),
            condition='New',
            price=random.randint(100, 500),
            quantity=1,
            owner=owner,
            image_url='book_images/default.png'
        )
    print("Dummy books created!")
