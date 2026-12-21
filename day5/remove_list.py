def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    a=int(input("Enter element to remove: "))

    list.remove(a)
    print(f"list after remove element :{list}")

    list.clear()
    print(f"list after clear element : {list}")
fun()    
         