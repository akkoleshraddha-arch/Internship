

class Car:
        def __init__(self,brand,model):
            self.brand = brand
            self.model = model

        def print_details(self):
            print(f"brand : {self.brand}")
            print(f"model : {self.model}")
c1 = Car("Tata","inova")
c2 = Car("Mahindra","Thar")
c1.print_details()
c2.print_details()