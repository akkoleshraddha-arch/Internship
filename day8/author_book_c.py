class Author:
    def __init__(self):
        self.a_name=input("Enter the book author name:")

    def print_details(self):
        print(f"author name:{self.a_name}")

class Book:
    def __init__(self,a1:Author):
        self.b_name=str(input("Enter book name:"))
        self.Auhtor=a1

    def print_details(self):
        print(f"book name: {self.b_name}")
        
        a1.print_details()    


a1 = Author()
a1.print_details()
b1 = Book(a1)
b1.print_details()