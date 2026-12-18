class Animal:
    def __init__(self, name: str):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def speak(self):
        print(f"{self.name} makes a sound.")


class Dog(Animal):
    def __init__(self, name: str, breed: str):
        # Best practice when adding new attributes (breed): call super().__init__
        # so Animal initializes name & is_alive without duplicating code or hardcoding Animal.
        super().__init__(name)
        self.breed = breed

    def speak(self):  # Overrides Animal.speak
        print(f"{self.name} ({self.breed}) says: Woof!")

    def fetch(self):  # Method specific to Dog
        print(f"{self.name} is fetching the ball.")


class Cat(Animal):
    def speak(self):  # Overrides Animal.speak
        print(f"{self.name} says: Meow!")


class Mouse(Animal):
    # No __init__ needed: since Mouse adds no new attributes,
    # it inherits Animal.__init__ automatically (just like Cat).
    def speak(self):  # Overrides Animal.speak
        print(f"{self.name} says: chirps!")


if __name__ == "__main__":
    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Whiskers")
    mouse = Mouse("Miki")

    print(f"{dog.name} alive? {dog.is_alive}")
    dog.eat()
    dog.speak()
    dog.fetch()

    cat.sleep()
    cat.speak()

    mouse.speak()
