class Book:
    def __init__ (self, title, author):
        self.title = title
        self.author = author
        self.pages_read = 0

    def record_reading(self, pages):
        self.pages_read += pages


book1 = Book("River", "A. Noor")
book2 = Book("Garden", "S. Ali")

book1.record_reading(5)
book1.record_reading(3)
print("Book1:" , book1.title , book1.pages_read)

book2.record_reading(4)
print("book2: ", book2.title, book2.pages_read)
