def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    odd=lambda n:n%2==1
    odd_list=list(filter(odd,number))
    print(f" odd num list from number:{odd_list}")
fun()    