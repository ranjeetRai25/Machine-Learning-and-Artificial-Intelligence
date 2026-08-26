


def digit_count(n):

    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count



n = int(input("enter the number: "))
print("count the digit: ",digit_count(n))

