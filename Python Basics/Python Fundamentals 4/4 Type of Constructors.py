

class Student: 

    def __init_(self): # dafault constructor
        print("obj is being constructed....")
        


    #instance Attribute 
    def __init__(self, name, cgpa): # parameterized constructor
        self.name = name
        self.cgpa = cgpa
        
    # instance method
    def get_cgpa(self):
        return self.cgpa
        
        

stud1 = Student("Ranjeet",9.8)
stud2 = Student("Rai",8.7)
stud3 = Student("Sonam",9.2)


print(f"{stud1.name} has cgpa = {stud1.get_cgpa()}")
