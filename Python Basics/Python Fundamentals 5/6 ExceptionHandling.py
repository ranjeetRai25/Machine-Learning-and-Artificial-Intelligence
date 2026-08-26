


# if we enter 0 input code will not excuted next line
# print(f"ans = {ans}")

# to tacke this we use exception handling

try:
    x = int(input("enter x: "))
    ans = 10/x

except ZeroDivisionError:
    print("Divide by 0 is not allowed")

except ValueError:
    print("Invalid input")

else:
    print(f"ans = {ans}")


finally:
    print("End of program")