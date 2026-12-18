# Polymorphism = Greek word that means to "have many forms or faces"
#                Poly = Many
#                Morphe = Form

#                TWO WAYS TO ACHIEVE POLYMORPHISM
#                1. Inheritance = An object could be treated of the same type as a parent class
#                2. "Duck typing" = Object must have necessary attributes/methods

import math
from abc import ABC, abstractmethod


# ------------------------------------------------------------------
# 1. POLYMORPHISM THROUGH INHERITANCE
# ------------------------------------------------------------------
class Shape(ABC):   
    @abstractmethod
    def area(self) -> float:
        pass


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side**2


class Triangle(Shape):
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height


class Pizza(Circle):
    def __init__(self, topping: str, radius: float):
        super().__init__(radius)
        self.topping = topping


# ------------------------------------------------------------------
# 2. POLYMORPHISM THROUGH "DUCK TYPING"
#    "If it looks like a duck and quacks like a duck, it must be a duck."
# ------------------------------------------------------------------
class Animal:
    alive = True


class Dog(Animal):
    def speak(self):
        print("WOOF!")


class Cat(Animal):
    def speak(self):
        print("MEOW!")


class Car:
    alive = False

    def speak(self):
        print("HONK!")


if __name__ == "__main__":
    print("=== 1. Inheritance ===")
    shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]
    for shape in shapes:
        print(f"{type(shape).__name__} area: {shape.area():.2f} cm^2")

    print("\n=== 2. Duck Typing ===")
    things = [Dog(), Cat(), Car()]
    for thing in things:
        thing.speak()
        print(f"Alive: {thing.alive}")
