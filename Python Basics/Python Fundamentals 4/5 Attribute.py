
class student:
    college_name = "ABC college" # Class Attribute 
    PI = 3.1

    def __init__(self, Name, Cgpa):
        self.name = Name #instance Attribute
        self.Cgpa = Cgpa
        self.PI = 3.14

stu1 = student("Ranjeet", 9.8) #object

print(stu1.name) #for printing this we have to write object name

print(stu1.college_name)
print(stu1.PI)