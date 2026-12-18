import math


class Shape:
    def __init__(self, color: str, is_filled: bool):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        status = "filled" if self.is_filled else "not filled"
        print(f"It is {self.color} and {status}.")


class Circle(Shape):
    def __init__(self, color: str, is_filled: bool, radius: float):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        super().describe()
        area = math.pi * self.radius ** 2
        print(f"It is a circle with an area of {area:.2f} cm^2.")


class Square(Shape):
    def __init__(self, color: str, is_filled: bool, width: float):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        super().describe()
        area = self.width ** 2
        print(f"It is a square with an area of {area:.2f} cm^2.")


class Triangle(Shape):
    def __init__(self, color: str, is_filled: bool, width: float, height: float):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    def describe(self):
        super().describe()
        area = (self.width * self.height) / 2
        print(f"It is a triangle with an area of {area:.2f} cm^2.")


if __name__ == "__main__":
    circle = Circle(color="red", is_filled=True, radius=5)
    square = Square(color="blue", is_filled=False, width=6)
    triangle = Triangle(color="yellow", is_filled=True, width=7, height=8)

    circle.describe()
    print()
    square.describe()
    print()
    triangle.describe()
