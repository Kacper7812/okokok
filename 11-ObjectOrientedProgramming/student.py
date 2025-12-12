# class definition
class Student():
    def __init__(self):
        self.name = ""
        self.age = 0
        self.year = "year"

def main():
    # object creation based on the class
    student1 = Student()
    student2 = Student()
    student3 = Student()
    student1.name = "Dominic"
    student1.age = 19
    student1.year = 2022
    student2.name = "Olivia"
    student2.age = 21
    student2.year = 2021
    student3.name = "Adam"
    student3.age = 22
    student3.year = 2025

    print('LIST OF STUDENTS')
    print('================')
    print(f'{student1.name}, {student1.age} years old, {student1.year}')
    print(f'{student2.name}, {student2.age} years old, {student2.year}')
    print(f"{student3.name}, {student3.age} years old, {student3.year}")

if __name__ == "__main__":
    main()