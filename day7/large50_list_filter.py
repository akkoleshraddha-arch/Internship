def fun():
    number=[100,25,391,44,52,16,77,28,94,10]
    print(f"list:{number}")
    large=lambda n:n>=50
    large_list=list(filter(large,number))
    print(f" large than 50 num list from number:{large_list}")
fun()    