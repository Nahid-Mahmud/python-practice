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
        super().__init__(name)  # Initialize name and is_alive from Animal
        self.breed = breed

    def speak(self):  # Overrides Animal.speak
        print(f"{self.name} ({self.breed}) says: Woof!")

    def fetch(self):  # Method specific to Dog
        print(f"{self.name} is fetching the ball.")


class Cat(Animal):
    def speak(self):  # Overrides Animal.speak
        print(f"{self.name} says: Meow!")


class Mouse(Animal):
    def __init__(self, name: str):
        super().__init__(name)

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
