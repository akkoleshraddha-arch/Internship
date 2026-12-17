Name= str(input("Enter Name: "))
Age = int(input("Enter Age: "))
City = str(input("Enter City: "))
print(f"name = {Name}")
print(f"age = {Age}")
print(f"city = {City.upper()}")



def fug1():
    if Age<=18:
        print(f"Minor")
    elif Age>=18 and Age<=59:
        print(f"Adult")
    else:
        print(f"Senior Citizen") 
fug1()

