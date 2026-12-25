class Engine:
    def __init__(self):
        self.power=int(input("Enter the engine power:"))

    def print_details(self):
        print(f"engine power:{self.power}")

class Car:
    def __init__(self,e1:Engine):
        self.model=str(input("Enter car model:"))
        self.brand=str(input("Enter car brand:"))
        self.Engine=e1

    def print_details(self):
        print(f"model: {self.model}")
        print(f"brand: {self.brand}")
        e1.print_details()    


e1 = Engine()
e1.print_details()
c1 = Car(e1)
c1.print_details()