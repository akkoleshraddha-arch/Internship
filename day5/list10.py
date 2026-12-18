def fun():
    list = []
    n=int(input("Enter how many element in list: "))
    for i in range(n):
        num=int(input("Enter the element: "))
        list.append(num)
    print(f"list ={list}")
    list10 = []
    for i in list:
        if i >10:
         list10.append(i)
    print(f"greater than 10 num of  list : {list10}")
fun()