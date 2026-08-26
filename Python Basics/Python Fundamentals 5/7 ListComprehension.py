

# Q if we have to print 0 to 5 square in lists

# using normal loops 

# square = []

# for i in range(6):
#     square.append(i*i)

# print(square)


# Using List Comprehension

Sq = [i*i for i in range(6)]
print(Sq) 

# if we print only odd number square

sq = [i*i for i in range(6) if i % 2 != 0]
print(sq)


# if we store 0 in place of negative number

list = [-2, -4, 3, 5, 2, -1]

new_List = [0 if i<0 else i for i in list]
print(new_List)

# for UpperCase value

words = ["hello", "python", "apnacollege"]

words = [val.upper() for val in words]

print(words)