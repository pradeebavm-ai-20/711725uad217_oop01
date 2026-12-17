class Member:
    def __init__(self, name, limit=3):
        self.name = name
        self.limit = limit
        self._books = []

    @property
    def books(self):
        return list(self._books)

    def can_borrow(self):
        return len(self._books) < self.limit

    def record(self, item):
        self._books.append(item)