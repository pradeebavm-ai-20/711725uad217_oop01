class Book:
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self.copies = copies

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))

    def loan_days(self):
        return 14

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        return False

    def __str__(self):
        return f"{self.title} by {self.author}"