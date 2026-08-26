
# f = open("D:\AI-Ml\Python lectures\Python Fundamentals 5\course.txt", "a")


# f.write("\n New text being added")

# f.close()

# create new file

# f = open("sample2.txt", "x")

# f.write("Some random tex")

# f.close()

#for over writing from starting and not erase all data

# f = open("sample2.txt", "r+")

# f.write("1234")
# print(f.read())

# f.close()

# for append over write and earse all data from file 

# f = open("sample2.txt", "a+")

# f.write("1234")
# print(f.read())

# f.close()

# for over writing
f = open("sample2.txt", "w+")

f.write("1234")
print(f.read())

f.close()

