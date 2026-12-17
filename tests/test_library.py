import pytest
from pathlib import Path
from book import Book
from library import Library
from database import Database

@pytest.fixture
def database(tmp_path: Path) -> Database:
    database_path: Path = tmp_path / "test_books.db"
    database: Database = Database(str(database_path))
    database.initialize_database()

    return database

@pytest.fixture
def library(database: Database) -> Library:
    return Library(database)

def test_empty_library(library: Library) -> None:
    assert library.view_books() == []

def test_add_book(library: Library) -> None:
    book: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)

    book_added: bool = library.add_book(book)
    library_books: list[Book] = library.view_books()

    assert book_added is True
    assert len(library_books) == 1
    assert library_books[0].title == "The Atlas Six"
    assert library_books[0].author == "Olivie Blake"
    assert library_books[0].genre == "Dark Academia"
    assert library_books[0].status == "Read"
    assert library_books[0].rating == 4.5
    assert library_books[0].book_id is not None
    assert library_books[0].book_id > 0

def test_add_duplicate_book(library: Library) -> None:
    book: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)
    
    book_added = library.add_book(book)

    assert book_added is True

    duplicate_book_added: bool = library.add_book(book)
    library_books: list[Book] = library.view_books()

    assert duplicate_book_added is False
    assert len(library_books) == 1

def test_view_books(library: Library) -> None:
    book_one: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)
    book_two: Book = Book("Starside", "Alex Aster", "Romantasy", "Read", 3.0)

    assert library.add_book(book_one) is True
    assert library.add_book(book_two) is True

    books: list[Book] = library.view_books()

    assert len(books) == 2
    assert books[0].title == "The Atlas Six"
    assert books[1].title == "Starside"

@pytest.mark.parametrize("search_parameter, expected_titles", 
                        [
                        ("Atlas", ["The Atlas Six", "The Atlas Paradox"]),
                        ("atlas", ["The Atlas Six", "The Atlas Paradox"]),
                        ("ATLAS", ["The Atlas Six", "The Atlas Paradox"]),
                        ("Starside", ["Starside"]),
                        ("Paradox", ["The Atlas Paradox"]),
                        ("Hobbit", [])
                        ])
def test_search_books(library: Library, search_parameter: str, expected_titles: list[str]) -> None:
    book_one: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)
    book_two: Book = Book("The Atlas Paradox", "Olivie Blake", "Dark Academia", "Want to Read", 0.0)
    book_three: Book = Book("Starside", "Alex Aster", "Romantasy", "Read", 3.0)

    assert library.add_book(book_one) is True
    assert library.add_book(book_two) is True
    assert library.add_book(book_three) is True

    search_results: list[str] = [ book.title for book in library.search_books(search_parameter)]

    assert search_results == expected_titles

def test_load_books(database: Database) -> None:
    book_one: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)
    book_two: Book = Book("The Atlas Paradox", "Olivie Blake", "Dark Academia", "Want to Read", 0.0)

    assert database.insert_book(book_one) is True
    assert database.insert_book(book_two) is True

    library: Library = Library(database)

    assert library.view_books() == []

    library.load_books()

    loaded_books: list[Book] = library.view_books()

    assert len(loaded_books) == 2
    assert loaded_books[0].title == book_one.title
    assert loaded_books[1].title == book_two.title

def test_update_book(library: Library) -> None:
    book: Book = Book("The Atlas Paradox", "Olivie Blake", "Dark Academia", "Want to Read", 0.0)

    assert library.add_book(book) is True

    library_books: list[Book] = library.view_books()

    assert len(library_books) == 1

    library_book: Book = library_books[0]

    assert library_book.status == book.status
    assert library_book.rating == book.rating
    assert library_book.book_id is not None

    library_book_id: int = library_book.book_id
    library_book_new_status: str = "Read"
    library_book_new_rating: float = 3.0

    assert library.update_book(library_book_id, library_book_new_status, library_book_new_rating) is True

    library_books = library.view_books()
    
    assert len(library_books) == 1
    
    library_book = library_books[0]
    
    assert library_book.title == book.title
    assert library_book.author == book.author
    assert library_book.genre == book.genre
    assert library_book.status == library_book_new_status
    assert library_book.rating == library_book_new_rating
    assert library_book.book_id == library_book_id

def test_update_nonexistent_book(library: Library) -> None:
    book: Book = Book("The Atlas Paradox", "Olivie Blake", "Dark Academia", "Want to Read", 0.0)
    
    assert library.add_book(book) is True
    
    library_books: list[Book] = library.view_books()
    
    assert len(library_books) == 1
    
    library_book: Book = library_books[0]
    
    assert library_book.status == book.status
    assert library_book.rating == book.rating
    assert library_book.book_id is not None

    original_book_id = library_book.book_id
    nonexistent_book_id: int = library_book.book_id + 100
    library_book_new_status: str = "Read"
    library_book_new_rating: float = 3.0

    assert library_book.book_id != nonexistent_book_id
    assert library.update_book(nonexistent_book_id, library_book_new_status, library_book_new_rating) is False

    library.load_books()
    library_books = library.view_books()
    
    assert len(library_books) == 1
    
    library_book = library_books[0]

    assert library_book.title == book.title
    assert library_book.author == book.author
    assert library_book.genre == book.genre
    assert library_book.status == book.status
    assert library_book.rating == book.rating
    assert library_book.book_id == original_book_id

def test_delete_book(library: Library) -> None:
    book_one: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)
    book_two: Book = Book("The Atlas Paradox", "Olivie Blake", "Dark Academia", "Want to Read", 0.0)
    
    assert library.add_book(book_one) is True
    assert library.add_book(book_two) is True

    library_books: list[Book] = library.view_books()

    assert len(library_books) == 2
    assert library_books[1].book_id is not None
    assert library_books[0].book_id is not None

    book_id_to_delete: int = library_books[1].book_id
    remaining_book_id: int = library_books[0].book_id

    deleted_book: list[tuple] = library.delete_book(book_id_to_delete)

    library_books = library.view_books()

    assert len(library_books) == 1

    remaining_book = library_books[0]

    assert deleted_book == [(book_two.title, book_two.author)]
    assert remaining_book.title == book_one.title
    assert remaining_book.author == book_one.author
    assert remaining_book.genre == book_one.genre
    assert remaining_book.status == book_one.status
    assert remaining_book.rating == book_one.rating
    assert remaining_book.book_id == remaining_book_id

def test_delete_nonexistent_book(library: Library) -> None:
    book_one: Book = Book("The Atlas Six", "Olivie Blake", "Dark Academia", "Read", 4.5)

    assert library.add_book(book_one) is True

    library_books: list[Book] = library.view_books()

    assert len(library_books) == 1

    library_book: Book = library_books[0]

    assert library_book.book_id is not None

    library_book_id: int = library_book.book_id
    false_book_id_to_delete: int = library_book_id + 100

    assert library.delete_book(false_book_id_to_delete) == []

    assert len(library.view_books()) == 1

    library.load_books()

    library_books = library.view_books()

    assert len(library_books) == 1

    library_book = library_books[0]

    assert library_book.title == book_one.title
    assert library_book.author == book_one.author
    assert library_book.genre == book_one.genre
    assert library_book.status == book_one.status
    assert library_book.rating == book_one.rating
    assert library_book.book_id == library_book_id



