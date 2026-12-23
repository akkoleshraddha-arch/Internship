#Given a list of numbers, use filter() to select numbers greater than 10, then use map() to double
def fun():
    numbers = [1, 2, 13, 24, 5, 6, 22, 18, 19, 10]
    print(f"list:{numbers}")
    print(f"--"*20)
    gr_10=lambda n : n>=10 
    gr_than_10=list(filter(gr_10,numbers))
    print(f"numbers greater than 10 : {gr_than_10}")
    double= lambda n : n *2 
    double_no=list(map(double,gr_than_10))
    print(f"greater than 10 numbers is duble: {double_no}")
fun()