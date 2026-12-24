class Student:

    def __init__(self):
       self.name=str(input("Enter student name:"))
       self.marks=int(input("Enter student marks:"))

                
    def print_details(self):
        print(f"name :{self.name}")
        print(f"marks :{self.marks}")

s4 = Student()

s4.print_details()                
