#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them
#to lowercase.

def fun():
    list1 =[]
    n=int(input("enter how many string in list :"))
    for i in range (n):
                    name=str(input("enter the string  : "))     
                    list1.append(name)
    print(f"--"*20)
    gr_3=lambda n : len(n)>3
    #filter
    lr=list(filter(gr_3,list1))
    print(f"string longer than 3 : {lr}")
    #map
    lower_case=lambda n : n.lower()
    lower1=list(map(lower_case,lr))
    print(f"upper case string which is longer than 3 : {lower1}")
fun()