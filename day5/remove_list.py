def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    a=int(input("Enter element to remove: "))
    list2 = []
    for i in list:
        if i != a:
            list2.append(i)
   
    print(f"list after remove element :{list2}")
fun()    
         