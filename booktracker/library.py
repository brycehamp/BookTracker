from book import Book
from database import Database

class Library:
    def __init__(self, database: Database):
        self.books: list[Book] = []
        self.database = database

    def add_book(self, book: Book) -> bool:
        successful_add: bool = self.database.insert_book(book)

        if successful_add:
            self.load_books()

        return successful_add

    def view_books(self) -> list[Book]:
        return self.books

    def search_books(self, search_parameter: str) -> list[Book]:
        matching_titles: list[Book] = []

        for b in self.books:
            if search_parameter.lower() in b.title.lower():
                matching_titles.append(b)

        return matching_titles

    def load_books(self) -> None:
        self.books = self.database.get_all_books()

    def update_book(self, book_id: int, new_status: str, new_rating: float) -> bool:
        changed_row: int = self.database.update_book(book_id, new_status, new_rating)

        if changed_row == 1:
            self.load_books()
            return True
        else:
            return False

    def delete_book(self, book_id: int) -> list[tuple]:
        deleted_book: list[tuple] = self.database.delete_book(book_id)

        if len(deleted_book) == 1:
            self.load_books()
        
        return deleted_book