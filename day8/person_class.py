
class Person:
        def __init__(self,name,age):
            self.Name = name
            self.Age = age

        def print_details(self):
            print(f"name : {self.Name}")
            print(f"age : {self.Age}")
P1 = Person("Shraddha",24)
P1.print_details()