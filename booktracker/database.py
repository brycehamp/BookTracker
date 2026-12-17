import sqlite3
from book import Book

class Database:
    def __init__(self, database_path: str):
        self.database_path = database_path

    def initialize_database(self) -> None:
        connection = sqlite3.connect(self.database_path)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                genre TEXT NOT NULL,
                status TEXT NOT NULL,
                rating REAL NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(title, author)
                );
                """
                )

            connection.commit()
        
        finally:
            connection.close()

    def insert_book(self, book: Book) -> bool:
        connection = sqlite3.connect(self.database_path)

        try:
            cursor = connection.cursor()
            
            cursor.execute("""
                INSERT INTO books (title, author, genre, status, rating)
                VALUES (?,?,?,?,?)
                """,
                (book.title, book.author, book.genre, book.status, book.rating)
                )
            connection.commit()
        except sqlite3.IntegrityError:
            connection.rollback()
            return False
        finally:
            connection.close()

        return True

    def update_book(self, book_id: int, new_status: str, new_rating: float) -> int:
        connection = sqlite3.connect(self.database_path)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE books
                SET status = ?, rating = ?
                WHERE id = ?
                """,
                (new_status, new_rating, book_id)
                )

            row_count = cursor.rowcount

            connection.commit()
            return row_count
        
        finally:
            connection.close()

        

    def delete_book(self, book_id: int) -> list[tuple]:
        connection = sqlite3.connect(self.database_path)

        try:
            cursor = connection.cursor()

            deleted_row = cursor.execute("""
            DELETE FROM books
            WHERE id = ?
            RETURNING title, author
            """,
            (book_id,)
            ).fetchall()

            connection.commit()
            return deleted_row
        
        finally:
            connection.close()

    def get_all_books(self) -> list[Book]:
        connection = sqlite3.connect(self.database_path) 
        
        try:
            cursor = connection.cursor()

            cursor.execute("""
                Select id,
                        title,
                        author,
                        genre,
                        status,
                        rating
                From books

                Order By id asc
                """
                )

            books_rows = cursor.fetchall()

            books: list[Book] = []
            
            for row in books_rows:
                books.append(Book(row[1], row[2], row[3], row[4], row[5], row[0]))
            
            return books
        
        finally:
            connection.close()