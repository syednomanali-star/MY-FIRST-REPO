class Student:

    @staticmethod
    def hello():
        print("hi")

    def __init__(self, fullname, age,college):
        self.name = fullname
        self.age = age
        self.clg = college
        print("new student aya re")

print(Student.hello())

s1 = Student("miya bhai", 20, "kosa ki haylo ab")
s2 = Student("salman khan", 25, "being human")
print(s1.name)
print(s1.age)
print(s1.clg)
print(s2.name)
print(s2.age)
print(s2.clg)

