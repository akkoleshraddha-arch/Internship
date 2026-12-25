class Student:
    def __init__(self):
        self.name=input("Enter the student name:")

    
class Classroom:
    def __init__(self):
        self.number=int(input("Enter the classroom num:"))           
        self.floor=int(input("Enter the classroom at witch floor:"))
        self.student=[]

    
    def print_details(self):
        print(f"classroom number:{self.number}")
        print(f"floor:{self.floor}")
        n=int(input("Enter how many num of student:"))
        for num in range(n):
          name=input("Enter student name:")
          self.student.append(name)
          print(f"student name :{name}")    
         
          
c1=Classroom()    
c1.print_details()