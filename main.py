from book import Book
from member import Member
from borrow_record import Borrow
from library import Library

# Create library object
library = Library()

# Main menu
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Add Member")
    print("4. Display Members")
    print("5. Add Borrow Record")
    print("6. Display Borrow Records")
    print("7. Search Book")
    print("8. Exit")

    choice = input("Enter your choice: ")

    # Add a new book
    # Add a new book
    if choice == "1":
        try:
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            quantity = int(input("Enter Quantity: "))

            book = Book(book_id, title, author, quantity)
            library.add_book(book)

        except ValueError:
            print("Invalid input! Please enter numbers for Book ID and Quantity.")

    # Display all books
    elif choice == "2":
        library.display_books()

    # Add a new member
   # Add a new member
    elif choice == "3":
        try:
            member_id = int(input("Enter Member ID: "))
            name = input("Enter Member Name: ")
            email = input("Enter Email: ")

            member = Member(member_id, name, email)
            library.add_member(member)

        except ValueError:
            print("Invalid input! Please enter a number for Member ID.")

    # Display all members
    elif choice == "4":
        library.display_members()

    # Add a borrow record
    # Add a borrow record
    elif choice == "5":
        try:
            borrow_id = int(input("Enter Borrow ID: "))
            member_name = input("Enter Member Name: ")
            book_title = input("Enter Book Title: ")

            borrow = Borrow(borrow_id, member_name, book_title)
            library.add_borrow(borrow)

        except ValueError:
            print("Invalid input! Please enter a number for Borrow ID.")

    # Display borrow records
    elif choice == "6":
        library.display_borrow()

    # Search for a book
    elif choice == "7":
        title = input("Enter Book Title: ")
        library.search_book(title)

    # Exit the program
    elif choice == "8":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.")