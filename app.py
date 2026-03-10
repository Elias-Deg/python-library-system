# app.py

from models import Book, User
from library_service import Library

def main():
    lib = Library()
    lib.load_from_file()  # Load existing data

    while True:
        print("\n=== Library Management System ===")
        print("1. Add a book")
        print("2. Find a book by title")
        print("3. Search books by keyword")
        print("4. List available books")
        print("5. Add a user")
        print("6. Borrow a book")
        print("7. Return a book")
        print("8. Calculate fine for a user")
        print("9. Save and exit")

        choice = input("Choose an option: ")

        if choice == '1':
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN (optional): ")
            book = Book(title, author, isbn or None)
            lib.add_book(book)
            print(f"Added: {book}")

        elif choice == '2':
            title = input("Enter title: ")
            book = lib.find_book(title)
            if book:
                print(book)
            else:
                print("Book not found.")

        elif choice == '3':
            keyword = input("Enter keyword: ")
            results = lib.search_books(keyword)
            if results:
                for b in results:
                    print(b)
            else:
                print("No matches.")

        elif choice == '4':
            available = lib.list_available_books()
            if available:
                for b in available:
                    print(b)
            else:
                print("No books available.")

        elif choice == '5':
            name = input("User name: ")
            email = input("Email: ")
            user = User(name, email)
            lib.add_user(user)
            print(f"Added user: {user}")

        elif choice == '6':
            email = input("User email: ")
            user = lib.find_user_by_email(email)
            if not user:
                print("User not found.")
                continue
            title = input("Book title to borrow: ")
            if lib.borrow_book(user, title):
                print(f"Book borrowed successfully. Due in 14 days.")
            # Error messages are printed inside borrow_book

        elif choice == '7':
            email = input("User email: ")
            user = lib.find_user_by_email(email)
            if not user:
                print("User not found.")
                continue
            title = input("Book title to return: ")
            if lib.return_book(user, title):
                print(f"Book returned successfully.")

        elif choice == '8':
            email = input("User email: ")
            user = lib.find_user_by_email(email)
            if not user:
                print("User not found.")
                continue
            # Optional fine parameters
            rate = float(input("Daily fine rate (default 0.50): ") or 0.50)
            max_fine = input("Maximum fine (optional, press Enter to skip): ")
            max_fine = float(max_fine) if max_fine else None
            grace = int(input("Grace days (default 0): ") or 0)
            fine = lib.calculate_user_fine(user, daily_rate=rate, max_fine=max_fine, grace_days=grace)
            print(f"Total fine for {user.name}: ${fine:.2f}")

        elif choice == '9':
            lib.save_to_file()
            print("Library saved. Goodbye!")
            break

        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()