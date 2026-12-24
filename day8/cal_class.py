class Calculator:

    def __init__(self):
       self.a=int(input("Enter num a:"))
       self.b=int(input("Enter num b:"))

                
    def print_details(self):
        print(f"num a :{self.a}")
        print(f"num b:{self.b}")

    def addition(self):
        return self.a+self.b

    def subtraction(self):
        return self.a-self.b 

    def multiply(self):
        return self.a*self.b

    def divide(self):
        return self.a/self.b   

c1 = Calculator()

c1.print_details()
print(f"Addition : {c1.addition()}") 
print(f"subtractio : {c1.subtraction()}")                
print(f"multiplication : {c1.multiply()}")                
print(f"division: {c1.divide()}")                

