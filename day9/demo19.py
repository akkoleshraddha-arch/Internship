#From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.
def fun():
    list1 =[]
    n1=int(input("enter how many numbers in list :"))
    for i in range (n1):
            num=int(input("enter the numbers  : "))     
            list1.append(num)
    print(f"--"*20)
    gr_10=lambda n : n>=10 
    gr_than_10=list(filter(gr_10,list1))
    print(f"numbers greater than 10 : {gr_than_10}")
    double= lambda n : n *2 
    double_no=list(map(double,gr_than_10))
    print(f"greater than 10 numbers is duble: {double_no}")
fun()