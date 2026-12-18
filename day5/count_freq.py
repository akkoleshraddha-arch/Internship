def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    a = int(input("Enter the number: "))
    count = 0
    for num in list:
        if num==a:
            count +=1
    
    print (f"frequency of a = {count} ")
fun()    
