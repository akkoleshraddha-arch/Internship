#Given a list of names, use map() to return the length of each name.
def fun():
    numbers =[]
    n=int(input("enter how many names in list :"))
    for i in range (n):
                name=str(input("enter the name  : "))     
                numbers.append(name)
    print(f"--"*20)
    print(f"using the map:")
    str_1=lambda str: len(str)
    str_len=list(map(str_1,numbers))
    print(f"length of string : {str_len}")
fun()