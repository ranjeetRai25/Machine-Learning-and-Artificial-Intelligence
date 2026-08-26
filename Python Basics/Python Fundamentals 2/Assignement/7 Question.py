



def input_number(n):
    while n != "Quit":
        if (n > 0):
            print("Positive number")
        elif(n < 0):
            print("negative number")
        else:
            print("Invalid number")


        n = int(input("enter the nuber again: "))

n = int(input("enter the number:"))
input_number(n)



