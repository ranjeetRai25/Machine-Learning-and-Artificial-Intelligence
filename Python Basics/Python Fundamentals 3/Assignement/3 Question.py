
list1 = list(map(int, input("enter list1 numbers: ").split()))

list2 = list(map(int, input("enter list2 numbers: ").split()))

result = list1 + list2

result.sort()
print(f"list1 = {list1} and list2 = {list2} and after merge {result}")

