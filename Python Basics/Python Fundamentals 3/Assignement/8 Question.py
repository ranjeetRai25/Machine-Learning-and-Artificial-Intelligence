
list1 = list(map(int,input("enter the element: ").split()))
list2 = list(map(int,input("enter the element: ").split()))



set1 = set(list1)
set2 = set(list2)

print("set1 = ",set1)

print("set2 = ",set2)

if set1.intersection(set2):
    print("share common element")
else:
    print("share no common element")




