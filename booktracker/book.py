class Book:
    def __init__(self, title: str, author: str, genre: str, status: str, rating: float, id: int | None = None):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status
        self.rating = rating
        self.id = id

    def to_dict(self) -> dict:
        book = {"title": self.title, 
                "author": self.author, 
                "genre": self.genre,
                "status": self.status,
                "rating": self.rating}
        
        return book

    @staticmethod
    def create_book(title, author, genre, status, rating) -> Book:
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

        if status.lower() in status_options:
            return True
        else:
            return False
        
