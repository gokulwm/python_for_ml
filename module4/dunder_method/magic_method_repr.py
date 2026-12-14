"""Create a Book class with:
- title and author attributes.
- __str__() returning something like The Alchemist by Paulo Coelho.
- __repr__() returning something like Book(title='The Alchemist', author='Paulo Coelho')."""

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return (f"{self.title} by {self.author}")
    def __repr__(self):
        return (f"title= '{self.title}', author= '{self.author}'")

b1 = Book("Wings Of Fire", "Sir APJ ABDUL KALAM")
print(b1)
print(repr(b1))