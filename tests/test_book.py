from book import Book
import pytest

@pytest.mark.parametrize("rating, expected_result", 
                         [
                            ("3.5", True),
                            ("0", True),
                            ("5", True),
                            (" 0.5 ", True),
                            ("-1", False),
                            ("6", False),
                            ("-0.1", False),
                            ("abc", False),
                            ("", False)
                         ])
def test_validate_rating(rating: str, expected_result: bool) -> None:
    
    result: bool = Book.validate_rating(rating)

    assert result is expected_result

@pytest.mark.parametrize("status, expected_result", 
                         [
                            ("Read", True),
                            ("Reading", True),
                            ("Want to Read", True),
                            ("read", True),
                            ("ReAdInG", True),
                            ("WANT TO READ", True),
                            (" Read ", True),
                            ("Currently Reading", False),
                            ("abc", False),
                            ("0", False),
                            ("", False)
                         ])
def test_validate_status(status: str, expected_result: bool) -> None:
    
    result: bool = Book.validate_status(status)

    assert result is expected_result

@pytest.mark.parametrize("book_id, expected_result", 
                         [
                            ("1", True),
                            ("100", True),
                            (" 5 ", True),
                            ("001", True),
                            ("0", False),
                            ("-1", False),
                            ("1.5", False),
                            ("abc", False),
                            ("1B6", False),
                            ("", False)
                         ])
def test_validate_id(book_id: str, expected_result: bool) -> None:
    
    result: bool = Book.validate_id(book_id)

    assert result is expected_result