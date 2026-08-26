

def is_prime(n):
    for i in range(1,n):
        if n % i == 0:
            return False
        else:
            return True

n = int(input("enter the number: "))
print(is_prime(n))