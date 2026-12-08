
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def display_person(self):
        print(f"----------------------------\nName: {self.name}\nAge: {self.age}\nCity: {self.city}\n----------------------------")

class Student(Person):
    def __init__(self, name, age, city, roll_number, grade, marks):
        super().__init__(name, age, city)

        self.roll_number = roll_number
        self.grade = grade
        self.marks = marks

    def display_student(self):
        print(f"----------------------------\nRoll number: {self.roll_number}\nGrade: {self.grade}\nMarks: {self.marks}")

student1 = Student("mathias", 13, "heisdorf", "AF-23", 7, "89%")
student2 = Student("Bob", 9, "New York", "GH-52", 7, "23%")
student3 = Student("jim", 16, "London", "CF-63", 9, "53%")

# student1
student1.display_person()
student1.display_student()
# student2
student2.display_person()
student2.display_student()
# student3
student3.display_person()
student3.display_student()