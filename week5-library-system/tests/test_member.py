from library_system.library import Library
from library_system.book import Book
from library_system.member import Member


def test_add_book():
    library = Library()

    book = Book("Python Programming", "Rahul Sharma", "101")
    library.add_book(book)

    assert "101" in library.books


def test_register_member():
    library = Library()

    member = Member("Kavya Reddy", "MEM001")
    library.register_member(member)

    assert "MEM001" in library.members


def test_borrow_book():
    library = Library()

    book = Book("Data Analytics", "Priya Iyer", "102")
    member = Member("Arjun Patel", "MEM002")

    library.add_book(book)
    library.register_member(member)

    result = library.borrow_book("MEM002", "102")

    assert result == True