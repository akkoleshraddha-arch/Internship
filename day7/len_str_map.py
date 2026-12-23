def fun():
    str=["pune","sangli","karad","latur","mumbai"]
    print(f"list: {str}")
    lenght=lambda n : len(n)
    lenght_list=list(map(lenght,str))
    print(f"lenght of string: {lenght_list}")
fun()    