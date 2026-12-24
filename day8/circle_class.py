

class Circle:
        def __init__(self):
            self.radius = 10
            

        def print_details(self):
            print(f"radius : {self.radius}")
            

        def area(self):
             return  3.14*self.radius * self.radius 
                       
c1 = Circle()
c1.print_details()

print(f"Area of Rectangle:",c1.area())
