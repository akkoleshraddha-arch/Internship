def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    add=lambda n:n+5
    add_list=list(map(add,number))
    print(f" added_ list:{add_list}")
fun()    