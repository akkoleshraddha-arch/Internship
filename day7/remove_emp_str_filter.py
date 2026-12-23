def fun():
    str1=["raja","","shahin","","shalvi","shubham","rani"]
    print(f"list :{str1}")
    string=lambda n:len(n)>0
    string_list=list(filter(string,str1))
    print(f"removed empty str in a str1:{string_list}")
fun()    