def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")

    list2 =[]
    n=int(input("Enter how many  elements in list2:"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list2.append(num)

    print(f"list2 ={list2}")  
    list3 = []
    for i in list:
         list3.insert(i)
    for i in list2:
         list3.insert(i)
        
    print(f"merge_list : {list3}")
fun()    