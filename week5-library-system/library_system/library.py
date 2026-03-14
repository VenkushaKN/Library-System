import json
from library_system.book import Book
from library_system.member import Member


class Library:

    def __init__(self):

        self.books = {}
        self.members = {}

    def add_book(self, book):

        self.books[book.isbn] = book

    def register_member(self, member):

        self.members[member.member_id] = member

    def find_book(self, isbn):

        return self.books.get(isbn)

    def find_member(self, member_id):

        return self.members.get(member_id)

    def borrow_book(self, member_id, isbn):

        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if not book or not member:
            return False

        if not book.available:
            return False

        if not member.borrow_book(isbn):
            return False

        book.check_out(member_id)

        return True

    def return_book(self, member_id, isbn):

        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if not book or not member:
            return False

        if member.return_book(isbn):
            book.return_book()
            return True

        return False

    def search_title(self, keyword):

        result = []

        for book in self.books.values():
            if keyword.lower() in book.title.lower():
                result.append(book)

        return result

    def save_books(self, path):

        data = [book.to_dict() for book in self.books.values()]

        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    def load_books(self, path):

        try:
            with open(path) as f:
                data = json.load(f)

            for b in data:
                book = Book.from_dict(b)
                self.books[book.isbn] = book

        except FileNotFoundError:
            pass

    def save_members(self, path):

        data = [m.to_dict() for m in self.members.values()]

        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    def load_members(self, path):

        try:
            with open(path) as f:
                data = json.load(f)

            for m in data:
                member = Member.from_dict(m)
                self.members[member.member_id] = member

        except FileNotFoundError:
            pass