class Product_store:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product_store.count += 1


    def get_info(self): #intance method 
        print(f"price of {self.name} is Rs.{self.price}")

    #class method
    @classmethod
    def get_count(cls):
        print(f"total product in store = {cls.count}")


    @staticmethod
    def Cal_discount(price, discount):
        final_price = price - discount*price/100
        print(f"final price of {phone.name} after discount = {final_price }")

    


phone = Product_store("Nokia", 10000)
Laptop = Product_store("HP", 50000)
Pen = Product_store("Link",20)

# Product_store.get_count()  # for count of product

phone.Cal_discount(phone.price, 10)
