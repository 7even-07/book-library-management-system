from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Book
from .permissions import role_required
from .scrapper import scrape_books

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("book_list")
        else:
            return render(request, "books/login.html", {"error": "Invalid credentials"})

    return render(request, "books/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")


def book_list(request):
    query = request.GET.get('q')
    category = request.GET.get("category")
    books = Book.objects.all()

    if query:
        books = books.filter(title__icontains=query)

    if category:
        books = books.filter(category=category)

    return render(request, "books/list.html", {
        "books": books,
        "categories": Book.CATEGORY_CHOICES
    })

@role_required(["Admin", "SuperAdmin"])
def add_book(request):
    if request.method == "POST":
        Book.objects.create(
            title=request.POST["title"],
            category=request.POST["category"],
            price=float(request.POST.get("price", 0)),
            description=request.POST["description"]
        )
        return redirect("book_list")
    return render(request, "books/add.html", {"categories": Book.CATEGORY_CHOICES})

def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, "books/detail.html", {"book": book})


@role_required(["Admin", "SuperAdmin"])
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == "POST":
        book.title = request.POST["title"]
        book.category = request.POST["category"]
        book.price = float(request.POST.get("price", 0))
        book.description = request.POST["description"]
        book.save()
        return redirect("book_list")
    return render(request, "books/edit.html", {"book": book, "categories": Book.CATEGORY_CHOICES })

@role_required(["SuperAdmin"])
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect("book_list")

@role_required(["Admin", "SuperAdmin"])
def scrape_view(request):
    books = None
    if request.method == "POST":
        category = request.POST["category"]

        category_map = {
            'Travel': 'travel_2/index.html',
            'Mystery': 'mystery_3/index.html',
            'Historical Fiction': 'historical-fiction_4/index.html',
            'Classics': 'classics_6/index.html',
            'Philosophy': 'philosophy_7/index.html',
            'Romance': 'romance_8/index.html',
            'Womens Fiction': 'womens-fiction_9/index.html',
            'Fiction': 'fiction_10/index.html',
            'Childrens': 'childrens_11/index.html',
            'Religion': 'religion_12/index.html',
            'Nonfiction': 'nonfiction_13/index.html',
            'Music': 'music_14/index.html',
            'Science Fiction': 'science-fiction_16/index.html',
            'Sports': 'sports_17/index.html',
        }

        if category in category_map:
            scrape_books(category_map[category], category)

            books = Book.objects.filter(category=category)
    return render(request, "books/scrape.html", {"books": books, "categories": Book.CATEGORY_CHOICES})

