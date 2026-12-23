def fun():
    number=[1,2,3,4,5,6,7,8,9,10]
    print(f"list:{number}")
    string=lambda n:str(n)
    string_list=list(map(string,number))
    print(f" string_ list:{string_list}")
fun()    