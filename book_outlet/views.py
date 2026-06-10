from django.shortcuts import render
from .models import Book
from django.http import Http404

# Create your views here.


def index(request):
    books = Book.objects.all()
    total_books = books.count()
    return render(
        request, "book_outlet/index.html", {"books": books, "total_books": total_books}
    )


def book_detail(request, slug):
    try:
        book = Book.objects.get(slug=slug)
    except Book.DoesNotExist:
        raise Http404("Book does not exist")
    return render(
        request,
        "book_outlet/book_detail.html",
        {
            "title": book.title,
            "rating": book.rating,
            "author": book.author,
            "is_bestelling": book.is_bestelling,
        },
    )
