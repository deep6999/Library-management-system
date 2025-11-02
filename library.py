import datetime
import json
import os


class Library:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.books = {}
        self.members = {}
        self.borrowed_books = {}
        self.load_data()  # Load saved data at start

    def save_data(self):
        """Save all library data to a JSON file"""
        data = {
            "books": self.books,
            "members": self.members,
            "borrowed_books": self.borrowed_books
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        """Load library data from JSON file (safe load)"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    data = json.load(f)

                    # Ensure data types are correct
                    self.books = data.get("books", {})
                    if not isinstance(self.books, dict):
                        self.books = {}

                    self.members = data.get("members", {})
                    if not isinstance(self.members, dict):
                        self.members = {}

                    self.borrowed_books = data.get("borrowed_books", {})
                    if not isinstance(self.borrowed_books, dict):
                        self.borrowed_books = {}

            except Exception:
                print("⚠️ Error reading data file, resetting library...")
                self.books = {}
                self.members = {}
                self.borrowed_books = {}
                self.save_data()

    def add_book(self):
        book_id = input("Enter book ID: ")
        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter book title: ")
        author = input("Enter author: ")

        self.books[book_id] = {
            'title': title,
            'author': author,
            'available': True
        }
        self.save_data()
        print(f"Book '{title}' added successfully!")

    def view_books(self):
        print("\n=== ALL BOOKS ===")
        if not self.books:
            print("No books in library!")
            return

        for book_id, book in self.books.items():
            status = "Available" if book['available'] else "Borrowed"
            print(f"ID: {book_id} | Title: {book['title']} | Author: {book['author']} | Status: {status}")

    def add_member(self):
        member_id = input("Enter member ID: ")
        if member_id in self.members:
            print("Member ID already exists!")
            return

        name = input("Enter member name: ")
        age = input("Enter age: ")
        contact = input("Enter contact number: ")
        address = input("Enter address: ")
        email = input("Enter email: ")

        self.members[member_id] = {
            "name": name,
            "age": age,
            "contact": contact,
            "address": address,
            "email": email
        }

        self.save_data()
        print(f"Member '{name}' added successfully!")

    def view_members(self):
        print("\n=== ALL MEMBERS ===")
        if not self.members:
            print("No members registered!")
            return

        for member_id, details in self.members.items():
            print(f"ID: {member_id} | Name: {details['name']} | Age: {details['age']} "
                  f"| Contact: {details['contact']} | Address: {details['address']} | Email: {details['email']}")

    def borrow_book(self):
        member_id = input("Enter your member ID: ")
        if member_id not in self.members:
            print("Member not found!")
            return

        book_id = input("Enter book ID to borrow: ")
        if book_id not in self.books:
            print("Book not found!")
            return

        if not self.books[book_id]['available']:
            print("Book is already borrowed!")
            return

        # Borrow the book
        self.books[book_id]['available'] = False
        borrow_date = datetime.datetime.now()
        due_date = borrow_date + datetime.timedelta(days=14)

        self.borrowed_books[book_id] = {
            'member_id': member_id,
            'borrow_date': borrow_date.strftime("%d-%m-%Y"),
            'due_date': due_date.strftime("%d-%m-%Y")
        }

        self.save_data()
        print(f"Book '{self.books[book_id]['title']}' borrowed successfully!")
        print(f"Due date: {due_date.strftime('%Y-%m-%d')}")

    def return_book(self):
        book_id = input("Enter book ID to return: ")

        if book_id not in self.borrowed_books:
            print("This book is not borrowed or doesn't exist!")
            return

        # Return the book
        self.books[book_id]['available'] = True
        book_title = self.books[book_id]['title']
        del self.borrowed_books[book_id]

        self.save_data()
        print(f"Book '{book_title}' returned successfully!")

    def view_borrowed_books(self):
        print("\n=== BORROWED BOOKS ===")
        if not self.borrowed_books:
            print("No books currently borrowed!")
            return

        for book_id, details in self.borrowed_books.items():
            book_title = self.books[book_id]['title']
            member_info = self.members[details['member_id']]
            print(f"Book: {book_title} | Borrowed by: {member_info['name']} | "
                  f"Due: {details['due_date']}")

    def search_book(self):
        search_term = input("Enter book title or author to search: ").lower()
        found_books = []

        for book_id, book in self.books.items():
            if (search_term in book['title'].lower() or
                    search_term in book['author'].lower()):
                found_books.append(book_id)

        if found_books:
            print("\n=== SEARCH RESULTS ===")
            for book_id in found_books:
                book = self.books[book_id]
                status = "Available" if book['available'] else "Borrowed"
                print(f"ID: {book_id} | Title: {book['title']} | Author: {book['author']} | Status: {status}")
        else:
            print("No books found!")


def main():
    library = Library()

    while True:
        print("\n" + "=" * 40)
        print("    LIBRARY MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Book")
        print("2. View All Books")
        print("3. Add Member")
        print("4. View All Members")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. View Borrowed Books")
        print("8. Search Book")
        print("9. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-9): ")

        if choice == '1':
            library.add_book()
        elif choice == '2':
            library.view_books()
        elif choice == '3':
            library.add_member()
        elif choice == '4':
            library.view_members()
        elif choice == '5':
            library.borrow_book()
        elif choice == '6':
            library.return_book()
        elif choice == '7':
            library.view_borrowed_books()
        elif choice == '8':
            library.search_book()
        elif choice == '9':
            print("Thank you for using Library Management System!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
