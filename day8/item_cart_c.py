#Q17.Create a class Itemwith name and price. 
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class item:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def print_details(self):
        print(f"name:{self.name}")
        print(f"price:{self.price}")


class Cart:
    def __init__(self):
        self.items = []

        i1 = item("Pen",10)
        self.items.append(i1)

        i2 = item("book",50)
        self.items.append(i2)

        i3= item("notbook",500)
        self.items.append(i3)

    def print_items_in_cart(self):
        for i in self.items:
            i.print_details()    
   
    def total(self):
        sum = 0
        for i in self.items:
            sum +=i.price
        return sum




c = Cart()
c.print_items_in_cart()
print("Total Price: ",c.total())