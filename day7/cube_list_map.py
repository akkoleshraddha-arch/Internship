def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    cube=lambda n:n ** 3
    cube_list=list(map(cube,number))
    print(f" cube of list:{cube_list}")
fun()    