def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    sqr=lambda n:n**2
    sqr_list=list(map(sqr,number))
    print(f"sqr number list:{sqr_list}")
fun()    