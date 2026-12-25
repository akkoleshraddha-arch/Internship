class Battery:
    def __init__(self):
        self.__capacity=int(input("Enter the capacity of battery:"))

    def print_details(self):
        print(f"capacity: {self.__capacity}") 

class Mobile:
    def __init__(self,b1:Battery):
        self.__model=input("Enter the mobile model:")           
        self.__company=input("Enter the mobile company:")

    def print_details(self):
        print(f"model:{self.__model}")
        print(f"company:{self.__company}")
        b1.print_details()

b1=Battery()
b1.print_details()
m1=Mobile(b1)
m1.print_details()