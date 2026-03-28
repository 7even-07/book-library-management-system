from django.test import TestCase
from .models import Book

class BookTest(TestCase):
    def test_create_book(self):
        book = Book.objects.create(
            title="Test Book",
            category="Travel",
            price=100,
            description="Test Desc"
        )
        self.assertEqual(book.title, "Test Book")