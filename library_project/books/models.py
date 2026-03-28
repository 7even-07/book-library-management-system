from django.db import models

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('Travel', 'Travel'),
        ('Mystery', 'Mystery'),
        ('Historical Fiction', 'Historical Fiction'),
        ('Classics', 'Classics'),
        ('Philosophy', 'Philosophy'),
        ('Romance', 'Romance'),
        ('Womens Fiction', 'Womens Fiction'),
        ('Fiction', 'Fiction'),
        ('Childrens', 'Childrens'),
        ('Religion', 'Religion'),
        ('Nonfiction', 'Nonfiction'),
        ('Music', 'Music'),
        ('Default', 'Default'),
        ('Science Fiction', 'Science Fiction'),
        ('Sports', 'Sports'),
        ('Add a comment', 'Add a comment'),
    ]

    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.title