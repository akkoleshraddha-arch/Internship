#Q17.Create a class Itemwith name and price. 
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def print_details(self):
        print(f"name:{self.name}")
        print(f"price:{self.price}")


class Order:
    def __init__(self,order_no):
        self.order_no=order_no
        self.product = []

        print("_"*30)
        p1 = Product("Pen",100)
        self.product.append(p1)

        print("_"*30)
        p2 = Product("book",500)
        self.product.append(p2)

        print("_"*30)
        p3= Product("notbook",200)
        self.product.append(p3)


    def print_order_details(self):
        print(f"order_no={self.order_no}")
        print("product.")
        print("_"*30)

        for i in self.product:
            i.print_details() 
        print("-"*30)
       
   
    def total(self):
        amount= 0
        for i in self.product:
            amount +=i.price
        return amount




o1= Order(101)
o1.print_order_details()
print("Total order amount: ",o1.total())