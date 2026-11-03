# region Imports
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

# endregion

# region Execute

def main() -> None:

    database = Database("booktracker/books.db")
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
                title: str = input("Title: ")
                author: str = input("Author: ")
                genre: str = input("Genre: ")
                status: str = get_valid_status(input("Status: "))
                rating: float = get_valid_rating(input("Rating: "))
                
                book = Book.create_book(title,
                                        author,
                                        genre,
                                        status,
                                        rating)
                library.add_book(book)

            case 2:
                library.view_books()

            case 3:
                library.search_books(input("Enter search parameters: "))

            case 4:
                library.update_book(input("Enter the title of the book you would like to update: "), 
                                    get_valid_status(input("New Status: ")),
                                    get_valid_rating(input("New Rating: ")))

            case 5:
                library.delete_book(input("Enter the title of the book you would like to delete: "), 
                                    input("Enter the author of the book you would like to delete: "))

            case 6:
                break

            case _:
                print("Invalid menu selection. Please try again.")

if __name__ == "__main__":
    main()

# endregion