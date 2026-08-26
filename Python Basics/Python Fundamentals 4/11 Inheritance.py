class Employee:

    # parent class attr
    start_time = "10am"
    end_time = "6pm"

    #parent class Method
    def change_time(self,new_end_time):
        self.end_time = new_end_time

# child Class
class Teacher(Employee):
    def __init__(self, subject):
        self.subject = subject

class AdminStaff(Employee):
    def __init__(self, role):
        self.role = role


staff1  = AdminStaff("manager")


# t1 = Teacher("Math")
# t1.change_time("5 pm")

# print(t1.subject, t1.start_time, t1.end_time)


print(staff1.role, staff1.start_time, staff1.end_time)