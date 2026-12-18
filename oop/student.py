class Student:
    # Class variables: shared across all Student instances
    class_year = 2026
    num_students = 0

    def __init__(self, name: str, age: int):
        # Instance variables: unique to each Student instance
        self.name = name
        self.age = age
        Student.num_students += 1

    def describe(self):
        print(f"{self.name}, age {self.age}, class of {Student.class_year}")


if __name__ == "__main__":
    student1 = Student("Alice", 20)
    student2 = Student("Bob", 21)

    student1.describe()
    student2.describe()
    print(f"Total students: {Student.num_students}")
    print(f"Class year via class: {Student.class_year}")
    print(f"Class year via instance: {student1.class_year}")
