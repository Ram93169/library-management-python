# Mini Project – Library Management System
# Console-based application using OOP + File Handling

class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def __str__(self):
        return f"{self.book_id},{self.title},{self.author},{self.copies}"


class Library:
    def __init__(self, filename="library.txt"):
        self.books = []
        self.filename = filename
        self.load_books()

    # ---------- File Handling ----------
    def load_books(self):
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    book_id, title, author, copies = line.split(",")
                    self.books.append(Book(book_id, title, author, int(copies)))
        except FileNotFoundError:
            pass  # Start with empty library

    def save_books(self):
        with open(self.filename, "w") as f:
            for book in self.books:
                f.write(str(book) + "\n")

    # ---------- Core Features ----------
    def add_book(self):
        book_id = input("Enter Book ID: ")

        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists!")
                return

        title = input("Enter Title: ")
        author = input("Enter Author: ")
        try:
            copies = int(input("Enter Copies: "))
        except ValueError:
            print("invalid number")
            return

        self.books.append(Book(book_id, title, author, copies))
        print("Book added successfully")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n--- Library Books ---")
        for book in self.books:
            print(f"ID: {book.book_id} | Title: {book.title} | Author: {book.author} | Copies: {book.copies}")

    def search_book(self):
        search_key = input("Enter Book ID or Title to search: ")
        found = False

        for book in self.books:
            if search_key.lower() in book.title.lower():
                print(f"ID: {book.book_id} | Title: {book.title} | Author: {book.author} | Copies: {book.copies}")
                found = True
                break

        if not found:
            print("Book not found")

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")
        found = False

        for book in self.books:
            if book.book_id == book_id:
                found = True
                if book.copies > 0:
                    book.copies -= 1
                    self.save_books()
                    print("Book issued successfully")
                    print(f"Remaining copies: {book.copies}")
                else:
                    print("No copies available")
                break

        if not found:
            print("Book not found")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        found = False

        for book in self.books:
            if book.book_id == book_id:
                book.copies += 1
                self.save_books()
                print("Book returned successfully")
                print(f"Available copies: {book.copies}")
                found = True
                break

        if not found:
            print("Book not found")


# ---------- Menu Loop ----------
def main():
    library = Library()

    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            library.search_book()
        elif choice == "4":
            library.issue_book()
        elif choice == "5":
            library.return_book()
        elif choice == "6":
            library.save_books()
            print("Library data saved. Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
