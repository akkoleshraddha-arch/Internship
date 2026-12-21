def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    list.sort()
    list.reverse()
    print("sorted list =", list)
    
    print("Second Largest Element =", list[1])
fun()    