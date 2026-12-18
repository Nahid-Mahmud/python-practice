# Static methods = A method that belong to a class rather than any object from that class (instance)
#                  Usually used for general utility functions

# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data


class Employee:
    def __init__(self, name: str, position: str):
        self.name = name
        self.position = position

    # Instance method: uses `self` to access an object's data
    def get_info(self) -> str:
        return f"{self.name} = {self.position}"

    # Static method: no `self` or `cls`; belongs to the class itself
    @staticmethod
    def is_valid_position(position: str) -> bool:
        valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
        return position in valid_positions


if __name__ == "__main__":
    # Call static method directly on the class (no object needed)
    print(Employee.is_valid_position("Manager"))
    print(Employee.is_valid_position("Rocket Scientist"))

    print()

    # Call instance method on objects
    employee1 = Employee("Eugene", "Manager")
    employee2 = Employee("Squidward", "Cashier")
    employee3 = Employee("Spongebob", "Cook")

    print(employee1.get_info())
    print(employee2.get_info())
    print(employee3.get_info())
