def fun():
    list =[]
    n=int(input("Enter how many  elements in list :"))
    for i in range(n):
        num = int(input("Enter the elements :"))
        list.append(num)

    print(f"list ={list}")
    even_list = []
    for i in list:
        if i % 2 == 0:
         even_list.append(i)
    print(f"even no list : {even_list}")
fun()