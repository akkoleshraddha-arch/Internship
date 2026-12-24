class Counter:
    def __init__(self):
        pass
    def display_value(self):
       self.inc=int(input("Enter the inc value:"))
       for self.i in range(self.inc):
            self.i +=1
            print(f"inc value:{self.i} ")

       self.dec=int(input("Enter the dec value:"))
       for self.d in range(self.dec):
           self.i -=1
           print(f"dec value: {self.i}")
c1 = Counter()
c1.display_value()
               
       
       

   