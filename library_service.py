# library_service.py

import json
import datetime
from models import Book, User
from utils.fine_calculator import calculate_fine

class Library:
    """Core service for managing books and users in the library."""

    def __init__(self):
        self.books = []   # List of Book objects
        self.users = []   # List of User objects

    # ---------- Book management ----------
    def add_book(self, book):
        """Add a book to the library."""
        self.books.append(book)

    def find_book(self, title):
        """
        Find a book by its exact title (case-insensitive).
        Returns the Book object or None if not found.
        """
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def search_books(self, keyword):
        """Search books by title or author containing the keyword (case-insensitive)."""
        keyword = keyword.lower()
        results = []
        for book in self.books:
            if keyword in book.title.lower() or keyword in book.author.lower():
                results.append(book)
        return results

    def list_available_books(self):
        """Return all books that are currently available."""
        return [book for book in self.books if book.is_available]

    # ---------- User management ----------
    def add_user(self, user):
        """Add a user to the library system."""
        self.users.append(user)

    def find_user_by_email(self, email):
        """Find a user by email (case-insensitive)."""
        for user in self.users:
            if user.email.lower() == email.lower():
                return user
        return None

    # ---------- Borrow/return logic ----------
    def borrow_book(self, user, book_title, days_allowed=14):
        """
        Allow a user to borrow a book if it's available.
        Returns True if successful, False otherwise.
        """
        book = self.find_book(book_title)
        if not book:
            print("Book not found.")
            return False
        if not book.is_available:
            print("Book is already checked out.")
            return False
        # Perform borrow
        book.check_out()
        user.borrow_book(book, days_allowed)
        return True

    def return_book(self, user, book_title):
        """
        Allow a user to return a borrowed book.
        Returns True if successful, False otherwise.
        """
        book = self.find_book(book_title)
        if not book:
            print("Book not found.")
            return False
        if book.is_available:
            print("Book was not checked out.")
            return False
        # Perform return
        book.return_book()
        user.return_book(book)
        return True

    # ---------- Fine calculation (pipeline style) ----------
    def calculate_user_fine(self, user, daily_rate=0.50, max_fine=None, grace_days=0):
        """
        Calculate total fine for a user using a pipeline approach.
        Returns the total fine amount.
        """
        today = datetime.date.today()

        # Step 1: Filter records where due date has passed
        overdue_records = [r for r in user.borrowed_books if r['due_date'] < today]

        # Step 2: Enrich each record with days overdue
        for rec in overdue_records:
            rec['days_overdue'] = (today - rec['due_date']).days

        # Step 3: Apply fine calculation to each record
        for rec in overdue_records:
            rec['fine'] = calculate_fine(
                rec['days_overdue'],
                daily_rate=daily_rate,
                max_fine=max_fine,
                grace_days=grace_days
            )

        # Step 4: Sum fines
        total = sum(rec['fine'] for rec in overdue_records)
        return total

    # ---------- Persistence (JSON) ----------
    def save_to_file(self, filename="library.json"):
        """Save both books and users to a JSON file."""
        data = {
            'books': [book.to_dict() for book in self.books],
            'users': [user.to_dict() for user in self.users]
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename="library.json"):
        """Load books and users from a JSON file."""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            self.books = [Book.from_dict(item) for item in data.get('books', [])]
            self.users = [User.from_dict(item) for item in data.get('users', [])]
        except FileNotFoundError:
            # Start with empty library if file doesn't exist
            self.books = []
            self.users = []
        except json.JSONDecodeError:
            print("Warning: Library file is corrupted. Starting empty.")
            self.books = []
            self.users = []