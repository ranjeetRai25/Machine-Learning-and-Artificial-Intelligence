

tup = (1,2,3,4,5,7,8,9,6)

tup1 = ()
tup2 = ()

for i in tup:
    if (i % 2 == 0):
        tup1 = tup1 + (i,)
    else:
        tup2 = tup2 + (i,)

    
print("All even number: ", tup1)
print("All odd number:  ", tup2)
