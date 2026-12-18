# Multilevel Inheritance: C inherits from B, which inherits from A
# Chain: Animal (Grandparent) -> Mammal (Parent) -> Dog (Child)


class Animal:
    # """Level 1 (Base / Grandparent class)."""

    def __init__(self, name: str):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Mammal(Animal):
    # """Level 2 (Parent class): inherits everything from Animal and adds mammal traits."""

    def __init__(self, name: str, fur_color: str):
        # Calls Animal.__init__ to set name and is_alive
        super().__init__(name)
        self.fur_color = fur_color

    def walk(self):
        print(f"{self.name} is walking on land.")


class Dog(Mammal):
    # """Level 3 (Child class): inherits from Mammal (and indirectly from Animal)."""

    def __init__(self, name: str, fur_color: str, breed: str):
        # Calls Mammal.__init__, which in turn calls Animal.__init__
        super().__init__(name, fur_color)
        self.breed = breed

    def bark(self):
        print(f"{self.name} ({self.breed}) says: Woof!")

    def eat(self):
        # Extends Animal.eat() using super()
        super().eat()
        print(f"{self.name} wags its tail after eating.")


if __name__ == "__main__":
    dog = Dog("Buddy", "Golden", "Golden Retriever")

    # Attributes inherited across all 3 levels:
    print(f"Name: {dog.name}")            # From Animal (Level 1)
    print(f"Alive: {dog.is_alive}")       # From Animal (Level 1)
    print(f"Fur color: {dog.fur_color}")  # From Mammal (Level 2)
    print(f"Breed: {dog.breed}")          # From Dog (Level 3)

    # Methods from all 3 levels:
    dog.sleep()  # Inherited from Animal (Level 1)
    dog.walk()   # Inherited from Mammal (Level 2)
    dog.bark()   # Defined in Dog (Level 3)
    dog.eat()    # Overridden in Dog, calls Animal.eat() via super()
