import pytest
from library import LibraryBook


@pytest.fixture
def book():
    return LibraryBook("Python Crash Course", "Eric Matthes")


def test_borrow_available_book(book):
    book.borrow("Tajesh")
    assert book.is_borrowed is True
    assert book.borrower == "Tajesh"


def test_double_borrow_raises_error(book):
    book.borrow("Tajesh")
    with pytest.raises(ValueError):
        book.borrow("Rakesh")


def test_return_unborrowed_book_raises_error(book):
    with pytest.raises(ValueError):
        book.return_book()