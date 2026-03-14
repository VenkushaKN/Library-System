from library_system.book import Book


def test_book_creation():
    book = Book("Python Programming", "Rahul Sharma", "101")

    assert book.title == "Python Programming"
    assert book.author == "Rahul Sharma"
    assert book.isbn == "101"
    assert book.available == True


def test_book_checkout():
    book = Book("Data Science Basics", "Priya Iyer", "102")

    result = book.check_out("MEM001")

    assert result == True
    assert book.available == False
    assert book.borrowed_by == "MEM001"


def test_book_return():
    book = Book("Machine Learning Guide", "Arjun Patel", "103")

    book.check_out("MEM002")
    book.return_book()

    assert book.available == True