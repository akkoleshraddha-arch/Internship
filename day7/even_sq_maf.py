def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    even=lambda n:n%2==0
    even_list=list(filter(even,number))
    print(f" even num list from number:{even_list}")
    sqr=lambda n:n**2
    sqr_list=list(map(sqr,even_list))
    print(f"sqr of even num list: {sqr_list}")
fun()    