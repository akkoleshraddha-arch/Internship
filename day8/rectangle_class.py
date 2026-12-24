

class Rectangle:
        def __init__(self,lenght,width):
            self.lenght = lenght
            self.width = width

        def print_details(self):
            print(f"lenght : {self.lenght}")
            print(f"width : {self.width}")

        def area(self):
             return self.lenght * self.width 
                       
r1 = Rectangle(5,3)
r2 = Rectangle(8,4)
r1.print_details()
r2.print_details()
print(f"Area of Rectangle:",r1.area())
print(f"Area of Rectangle:",r2.area())