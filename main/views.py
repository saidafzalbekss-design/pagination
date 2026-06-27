from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import FileResponse, Http404
from .models import Book


def book_list(request):
    books = Book.objects.all()

    q = request.GET.get('q', '')
    if q:
        books = books.filter(
            Q(title__icontains=q) |
            Q(author__icontains=q)
        )

    genre = request.GET.get('genre', '')
    if genre:
        books = books.filter(genre=genre)

    sort = request.GET.get('sort', 'title')
    allowed_sorts = ['title', '-title', 'price', '-price', 'year', '-year']
    if sort in allowed_sorts:
        books = books.order_by(sort)

    paginator = Paginator(books, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    genres = Book._meta.get_field('genre').choices

    context = {
        'page_obj': page_obj,
        'q': q,
        'genre': genre,
        'sort': sort,
        'genres': genres,
        'total': books.count(),
    }
    return render(request, 'main/book_list.html', context)


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'main/book_detail.html', {'book': book})


def book_download(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if not book.pdf_file:
        raise Http404("Bu kitob uchun PDF mavjud emas")
    return FileResponse(book.pdf_file.open(), as_attachment=True, filename=f"{book.title}.pdf")
