# region Imports
from pathlib import Path
from book import Book
from library import Library
from database import Database
# endregion

# region Helper Functions
def get_valid_status(status: str) -> str:
    while not Book.validate_status(status):
        status = input("You have entered an invalid status. Please choose \"Want to Read\", \"Read\", or \"Reading.\" Status: ")
    return status.capitalize()

def get_valid_rating(rating: str) -> float:
    while not Book.validate_rating(rating):
        rating = input("You have entered an invalid rating. Please choose a number between 0 and 5. Rating: ")
    return float(rating)

def get_valid_id(id: str) -> int:
    while not Book.validate_id(id):
        id = input("You have entered an invalid ID. Please enter an integer: ")
    return int(id)

def print_book_details(list_of_books: list[Book]) -> None:
    for b in list_of_books:
        print(f'ID: {b.book_id} | Title: {b.title} | Author: {b.author} | Genre: {b.genre} | Status: {b.status} | Rating: {b.rating}')

def get_valid_text(text: str, selection: str) -> str:
    while not text.strip():
        text = input(f'You have entered an invalid {selection}. Please try again: ')
    return text.strip()
# endregion

# region Execute

def main() -> None:

    database_path = Path(__file__).resolve().parent / "books.db"
    database = Database(str(database_path))
    library = Library(database)
    
    # database must be initialized and books must be loaded before any input.
    database.initialize_database()
    library.load_books()

    while True:
        choice = input("What would you like to do? \n 1. Add book \n 2. View books \n 3. Search for a book \n 4. Update a book \n 5. Remove a book \n 6. Exit \n Choice: ")
        
        while True:
            try:
                choice = int(choice)
                break
            except ValueError:
                choice = input("Selection is not an integer. Please try again. Selection: ")

        match choice:
            case 1:
                title: str = get_valid_text(input("Title: "), "title")
                author: str = get_valid_text(input("Author: "), "author")
                genre: str = get_valid_text(input("Genre: "), "genre")
                status: str = get_valid_status(input("Status: "))
                rating: float = get_valid_rating(input("Rating: "))
                
                book = Book.create_book(title,
                                        author,
                                        genre,
                                        status,
                                        rating)
                
                if not library.add_book(book):
                    print("You attempted to add a duplicate of an existing book in the library.")

            case 2:
                list_of_books: list[Book] = library.view_books()
                if not list_of_books:
                    print("This library has no books.")
                else:
                    print_book_details(list_of_books)

            case 3:
                search_results: list[Book] = library.search_books(input("Enter search parameters: "))
                if not search_results:
                    print("No books match your search criteria.")
                else:
                    print ("Search Results:")
                    print_book_details(search_results)

            case 4:
                temp_search_results: list[Book] = library.search_books(input("Search for the book you would like to update: "))

                if not temp_search_results:
                    print("No books match your search criteria.")
                else:
                    print ("Search Results. Note the ID for book updates:")
                    print_book_details(temp_search_results)

                    while True:
                        try:
                            book_id: int = int(input("Enter the ID of the book you would like to update: "))

                            if not any(b.book_id == book_id for b in temp_search_results):
                                print("An ID has been entered not belonging to one of the books from the search results. Please try again.")
                                continue

                            break
                        except ValueError:
                            print("ID must be an integer. Please try again.")

                    if not library.update_book(book_id,
                                                get_valid_status(input("New Status: ")),
                                                get_valid_rating(input("New Rating: "))):
                        print("Update failed. Please try again.")

            case 5:
                temp_search_results_del: list[Book] = library.search_books(input("Search for the book you would like to delete: "))

                if not temp_search_results_del:
                    print("No books match your search criteria.")
                else:
                    print ("Search Results. Note the ID for book deletion:")
                    print_book_details(temp_search_results_del)
                
                    while True:
                        try:
                            deleted_book_id: int = get_valid_id(input("Enter the ID of the book you would like to delete: "))
                            
                            if not any(b.book_id == deleted_book_id for b in temp_search_results_del):
                                print("An ID has been entered not belonging to one of the books from the search results. Please try again.")
                                continue

                            deleted_book: list[tuple] = library.delete_book(deleted_book_id)
                            
                            if len(deleted_book) == 1:
                                print(f"\"{deleted_book[0][0]}\" by {deleted_book[0][1]} has been removed from the library.")

                                break
                            else:
                                print("There are no books in the library matching the details you entered.")
                        except ValueError:
                            print("ID must be an integer. Please try again.")

            case 6:
                break

            case _:
                print("Invalid menu selection. Please try again.")

if __name__ == "__main__":
    main()
# endregion