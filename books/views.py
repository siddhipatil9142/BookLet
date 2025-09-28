from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Book
from .forms import BookForm
from users.models import User 
import os
from django.conf import settings


def home(request):
    books = Book.objects()
    search = request.GET.get('search')
    type_filter = request.GET.get('type')
    genre_filter = request.GET.get('genre')
    price_filter = request.GET.get('price')

    if search:
        books = books.filter(title__icontains=search)
    if type_filter:
        books = books.filter(category__iexact=type_filter)
    if genre_filter:
        books = books.filter(genre__iexact=genre_filter)
    if price_filter == 'low-high':
        books = books.order_by('price')
    elif price_filter == 'high-low':
        books = books.order_by('-price')

    book_list = []
    for book in books:
        seller = User.objects(username=book.owner_username).first()
        book_list.append({
            "book": book,
            "seller_name": seller.name if seller else "Unknown",
            "seller_discord": seller.discord_id if seller else "N/A"
        })

    sale_info = {}
    if 'username' in request.session:
        user = User.objects(username=request.session['username']).first()
        user_books = Book.objects(owner_username=request.session['username'])
        sale_info = {
            'username': request.session['username'],
            'full_name': user.name if user else 'N/A',
            'sold_books': len([b for b in user_books if b.sold]),
            'active_books': len([b for b in user_books if not b.sold])
        }

    return render(request, 'books/home.html', {
        'books': book_list,
        'sale_info': sale_info
    })


def seller_dashboard(request):
    if 'username' not in request.session:
        return redirect('login')

    user = User.objects(username=request.session['username']).first()
    books = Book.objects(owner_username=request.session['username'])

    sale_info = {
        'username': request.session['username'],
        'full_name': user.name if user else 'N/A',
        'sold_books': len([b for b in books if b.sold]),
        'active_books': len([b for b in books if not b.sold])
    }
    return render(request, 'books/seller_dashboard.html', {'books': books, 'sale_info': sale_info})


def making_list(request):
    if 'username' not in request.session:
        return redirect('login')

    form = BookForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data

        book = Book(
            owner_username=request.session['username'],
            title=data['title'],
            author=data['author'],
            category=data['category'] if data['category'] != 'Other' else data.get('other_category'),
            genre=data['genre'] if data['genre'] != 'Other' else data.get('other_genre'),
            condition=data['condition'],
            price=data['price'],
            quantity=data['quantity']
        )

        uploaded_file = form.cleaned_data.get('image')
        if uploaded_file:
            image_folder = os.path.join(settings.MEDIA_ROOT, 'books')
            os.makedirs(image_folder, exist_ok=True)
            image_path = os.path.join('books', uploaded_file.name)
            full_path = os.path.join(settings.MEDIA_ROOT, image_path)
            with open(full_path, 'wb+') as f:
                for chunk in uploaded_file.chunks():
                    f.write(chunk)
            book.image_url = image_path

        book.save()
        return redirect('seller_dashboard')
    return render(request, 'books/making_list.html', {'form': form})


def edit_book(request, book_id):
    book = Book.objects(id=book_id).first()
    if not book:
        return redirect('seller_dashboard')

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        try:
            book.price = float(request.POST.get('price', 0))
        except ValueError:
            book.price = 0.0
        book.condition = request.POST.get('condition')

        if request.FILES.get('image'):
            if book.image:
                book.image.replace(request.FILES['image'], content_type=request.FILES['image'].content_type)
            else:
                book.image.put(request.FILES['image'], content_type=request.FILES['image'].content_type)

        book.save()
        return redirect('seller_dashboard')

    return render(request, 'books/edit_book.html', {'book': book})


def delete_book(request, book_id):
    Book.objects(id=book_id).delete()
    return redirect('seller_dashboard')


def mark_as_sold(request, book_id):
    book = Book.objects(id=book_id).first()
    if book:
        book.sold = True
        book.save()
    return redirect('seller_dashboard')


def book_image(request, book_id):
    book = Book.objects(id=book_id).first()
    if book and book.image:
        return HttpResponse(book.image.read(), content_type=book.image.content_type)
    return HttpResponse(status=404)
