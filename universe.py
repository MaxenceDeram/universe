class Book:
    def __init__(self, title):
        self.title = title
        self.available = True

class Librarian:
    def lend_book(self, book):
        if book.available:
            book.available = False
            return "Book lent."
        return "Book not available."

class LibraryMember:
    def __init__(self, name):
        self.name = name

    def borrow(self, librarian, book):
        return librarian.lend_book(book)

class Administrator:
    def approve_member(self, member):
        return f"Member {member.name} approved."

book = Book("1984")
librarian = Librarian()
member = LibraryMember("Maxence")
admin = Administrator()

print(admin.approve_member(member))
print(member.borrow(librarian, book))
print(member.borrow(librarian, book))
