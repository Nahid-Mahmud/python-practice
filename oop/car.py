class Car:
    def __init__(
        self, model: str, year: int, color: str, for_sale: bool
    ):  # constructor
        self.model = model  
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.model}")

    def stop(self):
        print(f"You stopped the {self.model}")

    def describe(self):
        status = "for sale" if self.for_sale else "not for sale"
        print(f"{self.year} {self.color} {self.model} ({status})")

