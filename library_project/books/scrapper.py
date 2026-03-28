import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from .models import Book

BASE_URL = "http://books.toscrape.com/catalogue/category/books/"

def scrape_books(category_url, category_name):
    url = BASE_URL + category_url
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    books = soup.select('.product_pod')
    
    for book in books:
        title = book.h3.a['title']
        price = book.select_one('.price_color').text
        price = price.replace('£', '').replace('Â', '').strip()
        
        book_url = urljoin(url, book.h3.a['href'])
        book_page = requests.get(book_url)
        book_soup = BeautifulSoup(book_page.text, 'html.parser')

        description = book_soup.select_one('#product_description ~ p')
        description = description.text if description else "No description"
        if not Book.objects.filter(title=title).exists():
            Book.objects.create(
                title=title,
                category=category_name,
                price=float(price),
                description=description
            )