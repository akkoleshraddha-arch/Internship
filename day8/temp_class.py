class Temp:
    def __init__(self):
        self.celsius=float(input("Enter the celsius value:"))

    def print_details(self):
        print(f"celsius value: {self.celsius}")    

    def fahrenheit(self):
        self.f_value=9/5*self.celsius+32
        print(f"fahrenheit value of temp: {self.f_value}")    

t1 = Temp()
t1.print_details()
t1.fahrenheit()