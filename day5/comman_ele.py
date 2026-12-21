def main():
    list1 = []
    n = int(input("Enter how many element in list1: "))
    for i in range(n):
            num = int(input("Enter the element: "))
            list1.append(num)
    print(f"list1 = {list1}")
    list2 = []
    n = int(input("Enter how many element in list2: "))
    for i in range(n):
            num1= int(input("Enter the element: "))
            list2.append(num1)
    print(f"list2 = {list2}")
    common = []

    for i in list1:
        if i in list2:
            common.append(i)

    print("First List:", list1)
    print("Second List:", list2)
    print("Common Elements:", common)

main()