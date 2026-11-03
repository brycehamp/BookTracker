from book import Book
from database import Database

# TODO: make sure only one book with the same title and author can be in the library

class Library:
    def __init__(self, database: Database):
        self.books = []
        self.database = database

    def add_book(self, book):
        self.database.insert_book(book)
        self.load_books()

    def view_books(self):
        if not self.books:
            print("This library has no books.")
        else:
            for b in self.books:
                print(b.title)

    def search_books(self, search_parameter): # returns the id of the first matching title in the library
        matching_titles: list[Book] = []

        for b in self.books:
            if search_parameter.lower() in b.title.lower():
                matching_titles.append(b)

        if not matching_titles:
            print("No books found matching that title.")
            return
        else:
            for b in matching_titles:
                print("Book: " + b.title)
                print("Current Status: " + b.status)
                print("Current Rating: " + str(b.rating) + "\n")

            return matching_titles[0].id

    def load_books(self):
        self.books = self.database.get_all_books()

    def update_book(self, title, new_status, new_rating):
        id_of_book: int | None = self.search_books(title)

        if id_of_book is None: 
            return
        
        self.database.update_book(id_of_book, new_status, new_rating)
        self.load_books()
        print("New Status: " + new_status)
        print("New Rating: " + str(new_rating))
        return

    def delete_book(self, title: str, author: str):
        deleted_book: list[tuple] = self.database.delete_book(title.title(), author.title())

        if len(deleted_book) == 1:
            print(f"\"{deleted_book[0][0]}\" by {deleted_book[0][1]} has been removed from the library.")
            self.load_books()
            return
        
        print("There are no books in the library with that title and by that author.")