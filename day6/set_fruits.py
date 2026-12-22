def fun():
    fruits=set()
    n=int(input("Enter how many elements in set: "))
    for num in range(n):
        num=str(input("Enter fruits: "))
        fruits.add(num)
    print(f"set_1: {fruits}")
    for i in range(3):
        new=str(input("Enter new fruits: "))
        fruits.add(new)
    print(f"after adding new fruits :{fruits}")
    for i in range(2):
        remove=str(input("Enter removeble fruits: "))
        fruits.remove(remove)
    print(f"after removing fruits: {fruits} ")    

   
fun()    