tup = (1, 2, 3, 4, 5, "abc", 3.14)

# tup[2] = 10             #'tuple' object does not support item assignment so this is invalid statement

print(tup[2])

# for single value in tuple
tup = (1,)

print(type(tup))

# Slicing in tuple

tup = (1, 2, 3, 4, 5)

print(tup[2:4])

# Loops in tuple

tup = (1, 2, 3, 4, 5)

sum = 0
for val in tup:
    sum += val

print(f"sum of vals is {sum}")