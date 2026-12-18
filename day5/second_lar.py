def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    largest = list[0]
    second = None

    for i in list:
        if i > largest:
            second = largest
            largest = i
        elif i != largest and (second is None or i > second):
            second = i

    
    print("Second Largest Element:", second)
fun()    