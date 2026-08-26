
def Guessing_Game(n):
    Correct = 100
    while n != "correct":
        if (n > Correct):
            print("Too high")
        elif(n < Correct):
            print("Too low")
        else:
            print("Correct!")
            
        
        n = int(input("enter the number again "))

n = int(input("enter the number: "))
Guessing_Game(n)


    
    

