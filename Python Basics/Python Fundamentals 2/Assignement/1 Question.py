
salary = int(input("enter your salary: "))

if (salary < 30000):
    tax_rate = (salary*5)/100
    print("Final tax rate: ",tax_rate)
elif(salary > 30000 and salary <70000):
    tax_rate = (salary*15)/100
    print("Final tax rate: ",tax_rate)
elif( salary > 70000):
    tax_rate = (salary*25)/100
    print("Final tax rate: ",tax_rate)
else:
    print("wrong input!")

