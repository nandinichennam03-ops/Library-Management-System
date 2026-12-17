class Book:
    """Stores book details and manages book quantity."""

    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity

    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Quantity:", self.quantity)

    def borrow_book(self):
        if self.quantity > 0:
            self.quantity -= 1
            print("Book borrowed successfully!")
        else:
            print("Book is not available!")

    def return_book(self):
        self.quantity += 1
        print("Book returned successfully!")

    def update_quantity(self, quantity):
        self.quantity = quantity
        print("Book quantity updated successfully!")

# Create a new book
    def create_book(self):
        self.book_id = input("Enter Book ID: ")
        self.title = input("Enter Book Title: ")
        self.author = input("Enter Author Name: ")
        self.quantity = int(input("Enter Quantity: "))

        print("Book created successfully!")

if __name__ == "_main_":
    book1 = Book(1, "Python", "Nandini", 5)
    book1.display()