import csv

from book import Book
from member import Member
from borrow_record import Borrow
from file_manager import FileManager


class Library:
    """This class manages library operations"""

    def __init__(self):
        self.books = []
        self.members = []
        self.borrow_records = []
        self.file_manager = FileManager()

        self.load_books()
        self.load_members()
        self.load_borrow_records()

    # Add a new book
    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print("Book added successfully")

    # Display all books
    def display_books(self):
        for book in self.books:
            book.display()

    # Add a new member
    def add_member(self, member):
        self.members.append(member)
        self.save_members()
        print("Member added successfully")

    # Display all members
    def display_members(self):
        for member in self.members:
            member.display()

    # Add a borrowing record
    def add_borrow(self, borrow):
        self.borrow_records.append(borrow)
        self.save_borrow_records()
        print("Borrow record added successfully")

    # Display borrowing records
    def display_borrow(self):
        for borrow in self.borrow_records:
            borrow.display()

    # Search for a book
    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.display()
                return

        print("Book not found")

    # Save books to CSV
    def save_books(self):
        with open("data/books.csv", "w", newline="") as file:
            import csv
            writer = csv.writer(file)
            writer.writerow(["Book ID", "Title", "Author", "Quantity"])

            for book in self.books:
                writer.writerow([
                    book.book_id,
                    book.title,
                    book.author,
                    book.quantity
                ])

    # Save members to CSV
    def save_members(self):
        with open("data/members.csv", "w", newline="") as file:
            import csv
            writer = csv.writer(file)
            writer.writerow(["Member ID", "Name", "Email"])

            for member in self.members:
                writer.writerow([
                    member.member_id,
                    member.name,
                    member.email
                ])

    # Save borrowing records to CSV
    def save_borrow_records(self):
        with open("data/borrow_records.csv", "w", newline="") as file:
            import csv
            writer = csv.writer(file)
            writer.writerow(["Borrow ID", "Member Name", "Book Title"])

            for borrow in self.borrow_records:
                writer.writerow([
                    borrow.borrow_id,
                    borrow.member_name,
                    borrow.book_title
                ])
# Load books from CSV file
    def load_books(self):
        try:
            with open("data/books.csv", "r") as file:
                reader = csv.reader(file)
                next(reader , None)

                for row in reader:
                    book = Book(int(row[0]), row[1], row[2], int(row[3]))
                    self.books.append(book)

        except FileNotFoundError:
            print("Books file not found")

    # Load members from CSV file
    def load_members(self):
        try:
            with open("data/members.csv", "r") as file:
                reader = csv.reader(file)
                next(reader , None)

                for row in reader:
                    member = Member(int(row[0]), row[1], row[2])
                    self.members.append(member)

        except FileNotFoundError:
            print("Members file not found")

    # Load borrowing records from CSV file
    def load_borrow_records(self):
        try:
            with open("data/borrow_records.csv", "r") as file:
                reader = csv.reader(file)
                next(reader , None)

                for row in reader:
                    borrow = Borrow(int(row[0]), row[1], row[2])
                    self.borrow_records.append(borrow)

        except FileNotFoundError:
            print("Borrow records file not found")

