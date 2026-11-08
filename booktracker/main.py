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
                search_results: list[Book] = library.search_books(input("Enter search parameters: "))
                if not search_results:
                    print("No books match your search criteria.")
                else:
                    print ("Search Results:")
                    for b in search_results:
                        print(b.title)

            case 4:
                temp_search_results: list[Book] = library.search_books(input("Search for the book you would like to update: "))

                if not temp_search_results:
                    print("No books match your search criteria.")
                else:
                    print ("Search Results. Note the ID for book updates:")
                    for b in temp_search_results:
                        print(f'ID: {b.id} | Title: {b.title} | Author: {b.author} | Status: {b.status} | Rating: {b.rating}')

                    while True:
                        try:
                            book_id: int = int(input("Enter the ID of the book you would like to update: "))

                            if not any(b.id == book_id for b in temp_search_results):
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
                library.delete_book(input("Enter the title of the book you would like to delete: "), 
                                    input("Enter the author of the book you would like to delete: "))

            case 6:
                break

            case _:
                print("Invalid menu selection. Please try again.")

if __name__ == "__main__":
    main()

# endregion