info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice", "Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),

]

# 1. List all unique course

# unique_courses = set() #emty set
# for tup in info:
#     # print(tup[0])
#     unique_courses.add(tup[1])

# print(unique_courses)
   
# 2. list students enrolled in english
# for name, course in info:
#     if course == "English":
#         print(name)
    
# 3. Create dictionary(student, set of courses)

dict = {}

for name, course in info:
    if(dict.get(name) == None):  
        dict.update({name: set()})               #for new key value pair
        dict[name].add(course)                   # for access name from list and add courses in dict
    else:
        dict[name].add(course)

print(dict)

