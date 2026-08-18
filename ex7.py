# 7. Create a Student class with a constructor that accepts:
# name
# age
# course
# marks
# Display all information using a method.


class Student:
    def __init__(self, name, age, course, marks):
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display(self):
        print("Student name  is =", self.name)
        print("Student age is =", self.age)
        print("Student course is =", self.course)
        print("Stundent marks is =", self.marks)

s1= Student("Himasnhu", 24, "BCA", 2345)
s1.display()

s2=  Student("Shroff", 34, "MCA", 12345)
s2.display()