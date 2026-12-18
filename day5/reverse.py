def fun():
    list = []
    n = int(input("Enter how many element in list: "))
    for i in range(n):
        num = int(input("Enter the element: "))
        list.append(num)
    print(f"list = {list}")
    rev_list = []
    for i in list:
        rev_list.insert(0, i)
    print("reversed list :", rev_list)
fun()            