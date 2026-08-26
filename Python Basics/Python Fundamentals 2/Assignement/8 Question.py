

def calcualtor(a, b, operation):
    if operation == "+":
        print("addition", a + b)
    elif operation == "-":
        print("Subtraction",a-b)
    elif operation == "*":
        print("multiplication",a*b)
    elif operation == "/":
        print("Division", a/b)
    

a = int(input("enter  the number: "))
b = int(input("enter  the number: "))
operation = (input("enter the operator "))

calcualtor(a, b, operation)