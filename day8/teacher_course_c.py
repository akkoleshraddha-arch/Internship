class Teacher:
    def __init__(self):
        self.__name=input("Enter the teacher name:")

    def print_details(self):
        print(f"teacher name: {self.__name}") 

class Course:
    def __init__(self,t1:Teacher):
        self.__ID=int(input("Enter the course ID:"))           
        self.__name=input("Enter the course name:")

    def print_details(self):
        print(f"ID:{self.__ID}")
        print(f"course name:{self.__name}")
        t1.print_details()

t1=Teacher()
t1.print_details()
c1=Course(t1)
c1.print_details()