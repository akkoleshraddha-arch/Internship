class Book:
    def __init__(self):
        self.__title=str(input("Enter the book title:"))
        self.__author=str(input("Enter the book auther:"))

    def print_details(self):
        print(f"book title: {self.__title}")
        print(f"book auther:{self.__author}")

b1 = Book()
b1.print_details()        