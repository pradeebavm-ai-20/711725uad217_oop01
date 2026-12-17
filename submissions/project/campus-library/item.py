from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @abstractmethod
    def loan_days(self):
        ...

    @abstractmethod
    def describe(self):
        ...

    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return (
            type(self) is type(other)
            and self.title == other.title
            and self.author == other.author
        )