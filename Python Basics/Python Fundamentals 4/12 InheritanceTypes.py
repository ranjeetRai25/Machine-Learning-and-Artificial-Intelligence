# Multi level Inheritance


# class Employee:
#     start_time = "9am"
#     end_time = "6pm"

# class AdminStaff(Employee):
#     def __init__(self, role):
#         self.role = role

# class Accountant(AdminStaff):
#     def __init__(self, salary, role):
#         super().__init__(role)       # for calling parent class constructor
#         self.salary = salary

# acc1 = Accountant(25000, "CA")

# print(acc1.salary, acc1.role, acc1.start_time, acc1.end_time) 



# Multiple Inheritance

class Teacher:
    def __init__(self, salary):
        self.salary = salary

class Student:
    def __init__(self, gpa):
        self.gpa = gpa

class TA(Teacher, Student):
    def __init__(self, salary, gpa, name):
        super().__init__(salary)       # calling super constructor
        Student.__init__(self, gpa)
        self.name = name

ta1 = TA(50000, 9.8, "Ranjeet")

print(ta1.salary, ta1.gpa, ta1.name)
        




