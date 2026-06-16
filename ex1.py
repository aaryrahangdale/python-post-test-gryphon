class Person:
    def walk(self):
        print("Person is walking")

    def talk(self):
        print("Person is talking")


class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")


class Student(Person):
    def study(self):
        print("Student is studying")


# Teacher Object
t1 = Teacher()
t1.walk()
t1.talk()
t1.teach()

# Student Object
s1 = Student()
s1.walk()
s1.talk()
s1.study()