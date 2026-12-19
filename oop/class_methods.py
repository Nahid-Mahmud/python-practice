# Class methods = Allow operations related to the class itself
#                 Take (cls) as the first parameter, which represents the class itself.


class Student:
    count = 0
    total_gpa = 0

    def __init__(self, name: str, gpa: float):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    # INSTANCE METHOD
    def get_info(self) -> str:
        return f"{self.name} {self.gpa}"

    # CLASS METHODS
    @classmethod
    def get_count(cls) -> str:
        return f"Total # of students: {cls.count}"

    @classmethod
    def get_average_gpa(cls) -> str:
        if cls.count == 0:
            return "Average gpa: 0"
        return f"Average gpa: {cls.total_gpa / cls.count:.2f}"


if __name__ == "__main__":
    student1 = Student("Spongebob", 3.2)
    student2 = Student("Patrick", 2.0)
    student3 = Student("Sandy", 4.0)

    print(student1.get_info())
    print(student2.get_info())
    print(student3.get_info())
    print()
    print(Student.get_count())
    print(Student.get_average_gpa())
