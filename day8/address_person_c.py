class Address:
    def __init__(self,city:str,state:str):
        self._city=city
        self._state=state

    def print_details(self):
        print(f"city:{self._city}")
        print(f"state:{self._state}")


class Person:
    def __init__(self,name:str,a1:Address):
        self._name=name
        
        self.Author=a1

    def print_details(self):
        print(f"name: {self._name}")
        
        a1.print_details()    


a1 = Address("pune","Maharastra")
a1.print_details()
p1 = Person("Rani",a1)
p1.print_details()