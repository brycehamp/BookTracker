from __future__ import annotations

class Book:
    def __init__(self, title: str, author: str, genre: str, status: str, rating: float, book_id: int | None = None):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status
        self.rating = rating
        self.book_id = book_id

    @staticmethod
    def create_book(title: str, author: str, genre: str, status: str, rating: float) -> Book:
        book = Book(title.title(), author.title(), genre.capitalize(), status.capitalize(), rating)

        return book

    @staticmethod
    def validate_rating(rating: str) -> bool:
        try:
            rating_converted: float = float(rating)
            if 0.0 <= rating_converted <= 5.0:
                return True
            else:
                return False
        except ValueError:
            return False

    @staticmethod
    def validate_status(status: str) -> bool:
        status_options = ["want to read", "read", "reading"]

        if status.lower().strip() in status_options:
            return True
        else:
            return False

    @staticmethod
    def validate_id(book_id: str) -> bool:
        try:
            id_converted: int = int(book_id)
            
            return id_converted > 0
        except (ValueError, TypeError):
            return False
        
        
