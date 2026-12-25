#Q17.Create a class Itemwith name and price. 
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Emp:
    def __init__(self,name,salary):
        self._name = name
        self._salary = salary
    def print_details(self):
        print(f"name:{self._name}")
        print(f"salary:{self._salary}")


class Company:
    def __init__(self,c_name):
        self._c_name=c_name
        self._Emp=[]

        e1 = Emp("shraddhs",10000)
        self._Emp.append(e1)

        e2 = Emp("Ram",50000)
        self._Emp.append(e2)

        e3= Emp("Sakshi",20000)
        self._Emp.append(e3)

    def print_details(self):
        print(f"company name:{self._c_name}")
        print(f"Emp details.")
        for i in self._Emp:
            i.print_details()    
   
    



c1 = Company("sunbeam")
c1.print_details()
