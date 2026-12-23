def fun():
    str1=["raja","shahin","shalvi","shubham","rani"]
    print(f"list :{str1}")
    lenght=lambda str:len(str)>4
    lenght_list=list(filter(lenght,str1))
    print(f"str lenght large than 4 in str1:{lenght_list}")
fun()    