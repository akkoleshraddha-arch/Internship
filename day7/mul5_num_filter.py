def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    mul=lambda n:n%5==0
    mul_list=list(filter(mul,number))
    print(f" multiples of 5 num list from number:{mul_list}")
fun()    