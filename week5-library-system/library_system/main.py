from library_system.library import Library
from library_system.book import Book
from library_system.member import Member


def menu():

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. View Books")
    print("7. Save & Exit")


def main():

    library = Library()

    library.load_books("data/books.json")
    library.load_members("data/members.json")

    while True:

        menu()

        choice = input("Enter choice: ")

        if choice == "1":

            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")

            book = Book(title, author, isbn)

            library.add_book(book)

            print("Book added")

        elif choice == "2":

            name = input("Name: ")
            member_id = input("Member ID: ")

            member = Member(name, member_id)

            library.register_member(member)

            print("Member registered")

        elif choice == "3":

            member = input("Member ID: ")
            isbn = input("ISBN: ")

            if library.borrow_book(member, isbn):
                print("Book borrowed")
            else:
                print("Borrow failed")

        elif choice == "4":

            member = input("Member ID: ")
            isbn = input("ISBN: ")

            if library.return_book(member, isbn):
                print("Book returned")
            else:
                print("Return failed")

        elif choice == "5":

            keyword = input("Enter title: ")

            books = library.search_title(keyword)

            for b in books:
                print(b)

        elif choice == "6":

            for book in library.books.values():
                print(book)

        elif choice == "7":

            library.save_books("data/books.json")
            library.save_members("data/members.json")

            print("Data saved")

            break


if __name__ == "__main__":
    main()