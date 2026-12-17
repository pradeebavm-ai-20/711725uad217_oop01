from item import Item


class EBook(Item):
    def __init__(self, title, author, size_mb):
        super().__init__(title, author)
        self.size_mb = size_mb

    def borrow(self):
        return True

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.size_mb} MB)"

    def loan_days(self):
        return 7