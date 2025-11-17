class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display(self):
        print(f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}")

class Library:
    def __init__(self):
        self.file_name = "books.txt"

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        with open(self.file_name, "a") as f:
            f.write(f"{book_id},{title},{author}\n")
        print("Book added successfully!")

    def display_books(self):
        try:
            with open(self.file_name, "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    print(f"Book ID: {data[0]}, Title: {data[1]}, Author: {data[2]}")
        except FileNotFoundError:
            print("No books found!")

    def search_book(self):
        key = input("Enter title or author to search: ")
        found = False
        with open(self.file_name, "r") as f:
            for line in f:
                if key.lower() in line.lower():
                    print("Book Found:", line.strip())
                    found = True
        if not found:
            print("Book not found!")

library = Library()
while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.display_books()
    elif choice == "3":
        library.search_book()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
