import math
from abc import ABC, abstractmethod


def fmt_num(value):
    rounded = round(value, 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(int(round(rounded)))
    return f"{rounded:.2f}"


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    @abstractmethod
    def perimeter(self):
        ...

    def describe(self):
        return (
            f"{type(self).__name__}: "
            f"area {fmt_num(self.area())}, "
            f"perimeter {fmt_num(self.perimeter())}"
        )


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


def total_area(shapes):
    return sum(shape.area() for shape in shapes)


shapes = [Circle(2), Rectangle(3, 4)]
for s in shapes:
    print(s.describe())
print(round(total_area(shapes), 2))