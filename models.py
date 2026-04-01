from django.db import models

# User Model
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name


# Book Model
class Book(models.Model):
    BOOK_TYPES = [
        ('Fiction', 'Fiction'),
        ('Non-Fiction', 'Non-Fiction'),
        ('Education', 'Education'),
        ('Science', 'Science'),
    ]

    book_name = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=BOOK_TYPES)
    stock = models.PositiveIntegerField()

    def __str__(self):
        return self.book_name