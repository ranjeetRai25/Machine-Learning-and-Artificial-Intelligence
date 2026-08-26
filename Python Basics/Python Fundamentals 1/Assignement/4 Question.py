# The user enters a string containing a number (for example, "45").
# Convert the string into:

# an integer

# a float

# a string again

# Print all three values along with their data types.

x = input("enter the value: ")

y = int(x)
z = float(x)
m = str(x)

print(type(y), y)
print(type(z), z)
print(type(m), m)