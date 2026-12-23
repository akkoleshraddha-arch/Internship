def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    mul=lambda n:n*10
    mul_list=list(map(mul,number))
    print(f"miltiply by 10 list:{mul_list}")
fun()    