#Given a list of strings, use filter() to remove empty strings.
def fun():
    list1 =[]
    n=int(input("enter how many names in list :"))
    for i in range (n):
                    name=str(input("enter the name  : "))     
                    list1.append(name)
    print(f"--"*20)
    str1_r= lambda n:len(n)>0
    str_empty=list(filter(str1_r,name))
    print(f"remove empty string  :{str_empty}")
fun()