from book import Book

def test_validate_rating_valid():
    # Arrange
    rating = "3.5"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is True

def test_min_rating_valid():
    # Arrange
    rating = "0"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is True

def test_max_rating_valid():
    # Arrange
    rating = "5"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is True

def test_below_min_rating_invalid():
    # Arrange
    rating = "-1"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is False

def test_above_max_rating_invalid():
    # Arrange
    rating = "6"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is False

def test_non_numeric_rating_invalid():
    # Arrange
    rating = "abc"

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is False

def test_empty_rating_invalid():
    # Arrange
    rating = ""

    # Act
    result = Book.validate_rating(rating)

    # Assert
    assert result is False