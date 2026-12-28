#Given a list of strings, use filter() to keep only strings with length greater than 4.
def fun():
    list1 =[]
    n=int(input("enter how many num in list :"))
    for i in range (n):
                name=str(input("enter the numbers  : "))     
                list1.append(name)
    print(f"--"*20)
    gr_4=lambda n : len(n)>4
    
    gr=list(filter(gr_4,list1))
    print(f"string greater than 4 : {gr}")
    #map
    
fun()