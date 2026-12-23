def fun():
    str1=["raja","shahin","shalvi","shubham","rani"]
    print(f"list :{str1}")
    upper=lambda str:str.upper()
    upper_list=list(map(upper,str1))
    print(f"str1 in uppercase:{upper_list}")
fun()    