
#Given a list of strings, use map() to convert all strings to uppercase.
def fun():
    numbers =[]
    n=int(input("enter how many names in list :"))
    for i in range (n):
            name=str(input("enter the name  : "))     
            numbers.append(name)
    
    str_upper=lambda str: str.upper()
    str_upper1=list(map(str_upper,numbers))
    print(f"list of string to uppercase:{str_upper1}")
fun()