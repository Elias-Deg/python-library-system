# models.py

import datetime

class Book:
    """Represents a book in the library."""

    def __init__(self, title, author, isbn=None):
        """Initialize a new book with title, author, and optional ISBN."""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True  # Available by default

    def check_out(self):
        """Mark the book as borrowed if available."""
        if not self.is_available:
            raise ValueError(f"Book '{self.title}' is already checked out.")
        self.is_available = False

    def return_book(self):
        """Mark the book as available again."""
        self.is_available = True

    def to_dict(self):
        """Convert Book object to dictionary for JSON serialization."""
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'is_available': self.is_available
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Book object from a dictionary (used when loading from JSON)."""
        book = cls(data['title'], data['author'], data.get('isbn'))
        book.is_available = data['is_available']
        return book

    def __str__(self):
        """User-friendly string representation."""
        status = "Available" if self.is_available else "Checked out"
        return f"'{self.title}' by {self.author} [{status}]"


class User:
    """Represents a library user with borrowed books and due dates."""

    def __init__(self, name, email, user_id=None):
        self.name = name
        self.email = email
        self.user_id = user_id or id(self)  # Simple unique ID
        # Each borrowed book is stored as a dict: {'book_id': str, 'due_date': datetime.date}
        self.borrowed_books = []

    def borrow_book(self, book, days_allowed=14):
        """Record a borrowed book with its due date (default 14 days from today)."""
        due = datetime.date.today() + datetime.timedelta(days=days_allowed)
        self.borrowed_books.append({
            'book_id': book.isbn or book.title,  # Use ISBN if available, otherwise title
            'due_date': due
        })

    def return_book(self, book):
        """Remove the borrowing record for a returned book."""
        key = book.isbn or book.title
        self.borrowed_books = [b for b in self.borrowed_books if b['book_id'] != key]

    def to_dict(self):
        """Convert User object to dictionary for JSON serialization (dates to isoformat)."""
        borrowed = [
            {'book_id': b['book_id'], 'due_date': b['due_date'].isoformat()}
            for b in self.borrowed_books
        ]
        return {
            'name': self.name,
            'email': self.email,
            'user_id': self.user_id,
            'borrowed_books': borrowed
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary (parses dates from isoformat)."""
        user = cls(data['name'], data['email'], data['user_id'])
        # Reconstruct due_date from string
        user.borrowed_books = [
            {'book_id': b['book_id'], 'due_date': datetime.date.fromisoformat(b['due_date'])}
            for b in data['borrowed_books']
        ]
        return user

    def __str__(self):
        return f"{self.name} ({self.email})"