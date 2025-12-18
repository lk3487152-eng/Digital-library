# =======================
# Book Class
# =======================
class Book:
    def __init__(self, title, Auther, book_id, total_copies):
        self.title = title
        self.Author = Auther
        self.book_id = book_id
        self.__total_copies = total_copies       
        self.__available_copies = total_copies     

    # Getter
    def get_available_copies(self):
        return self.__available_copies

    # Borrow book
    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            return True
        return False

    # Return book
    def return_book(self):
        if self.__available_copies < self.__total_copies:
            self.__available_copies += 1


# =======================
# User Class
# =======================
class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def view_borrowed_books(self):
        if not self.borrowed_books:
            print("No borrowed books")
        else:
            print(f"{self.name}'s Borrowed Books:")
            for book in self.borrowed_books:
                print("-", book.title)


# =======================
# Library Class
# =======================
class Library:
    def __init__(self):
        self.books = []

    # Add Book
    def add_book(self, title, writer, book_id, copies):
        book = Book(title, writer, book_id, copies)
        self.books.append(book)
        print("Book added successfully")

    # Show All Books
    def show_books(self):
        if not self.books:
            print("No book in library")
            return

        for book in self.books:
            print("----------------")
            print("ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.Author)
            print("Available Copies:", book.get_available_copies())

    # Search Book by Title
    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print("Book Found")
                print("Title:", book.title)
                print("Author:", book.Author)
                print("Available Copies:", book.get_available_copies())
                return book
        print("Book not found")
        return None
    
    # Search Book by Author

    def search_by_author(self, Author):
        found = False
        for book in self.books:
            if book.Author.lower() == Author.lower():
                if not found:
                    print("Books by this author:")
                print("----------------")
                print("ID:", book.book_id)
                print("Title:", book.title)
                print("Available Copies:", book.get_available_copies())
                found = True
        if not found:
             print("No book found by this author")
             
    # Borrow Book
    def borrow_book(self, title, user):
        book = self.search_book(title)
        if book:
            if book.borrow_book():
                user.borrowed_books.append(book)
                print(f"{user.name} borrowed '{book.title}'")
            else:
                print("Book not available")

    # Return Book
    def return_book(self, title, user):
        for book in user.borrowed_books:
            if book.title.lower() == title.lower():
                book.return_book()
                user.borrowed_books.remove(book)
                print("Book returned successfully")
                return
        print("You did not borrow this book")


# =======================
# Main Program (Menu)
# =======================
library = Library()
user = User(input("Enter your name: "))

while True:
    print("""
Welcome to Library Management System
1. Add Book
2. Search Book by Titel
3. Search Book by Aurther
4. Borrow Book
5. Return book
6. View All Book
7. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Book Title: ")
        writer = input("Writer Name: ")
        book_id = input("Book ID: ")
        copies = int(input("Total Copies: "))
        library.add_book(title, writer, book_id, copies)

    elif choice == "2":
        title = input("Enter book title to search: ")
        library.search_book(title)

    elif choice == "3":
        Author = input("Enter book Author to search: ")
        library.search_by_author(Author)

    elif choice == "4":
        title = input("Enter book title to borrow: ")
        library.borrow_book(title, user)

    elif choice == "5":
        title = input("Enter book title to return: ")
        library.return_book(title, user)

    elif choice == "6":
       
        library.show_books()

    elif choice == "7":
        print("Program closed")
        break

    else:
        print("Invalid choice")
