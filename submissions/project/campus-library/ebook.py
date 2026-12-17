from book import Book


class EBook(Book):
    def __init__(self, title, author, licenses=1):
        super().__init__(title, author, copies=licenses)

    def loan_days(self):
        return 7