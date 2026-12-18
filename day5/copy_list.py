def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    list2 = []
    for i in list:
        list2.append(i)

    print(f"list2 : {list2}")   
fun()