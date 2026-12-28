#Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32

class temp:
    def __init__(self):
        self.celsius=int(input("enter the temp value : "))
        print(f"celsius value : {self.celsius}")
    def fahrenheit(self):
        self.fah_value=9/5*self.celsius+32
        print(f"fahrenheit temp : {self.fah_value}")   
f1=temp()
f1.fahrenheit()