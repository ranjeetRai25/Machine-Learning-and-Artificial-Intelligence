

class BankAccount:
    def __init__(self, name, balance):
        self.name = name                # Public
        # self._balance = balance         # protected  
        self.__balance = balance        # private - data mangling

    def get_balance(self):         #getter
        return self.__balance

    def set_balance(self, newBalance): #setter
        self.__balance = newBalance


    
acc1 = BankAccount("Ranjeet", 100_000)
acc2 = BankAccount("Rai", 200_000)

acc1.set_balance(500000)

print(acc1.name, acc1._BankAccount__balance) # if we access like this then there is no concept of getter and setter



        