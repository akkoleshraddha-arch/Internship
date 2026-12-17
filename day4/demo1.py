name = str(input("Enter the Name: "))
age = int(input("Enter age: :"))
city = str(input("Enter city: "))
print(f"name: = {name}")
print(f"age: = {age}")
print(f"city: = {city.upper()}")

if age<=18:
    print(f"Minor")
elif age>=18 and age<=59:
    print(f"Adult")
else:
    print(f"Senior Citizen")

