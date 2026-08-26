
x = str(input("enter the string: "))

spaces = 0

for i in x:
    if(i == " "):
        
        spaces += 1

print(f"total number of spaces {spaces}")
