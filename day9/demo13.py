#Given a list of numbers, use filter() to extract numbers greater than 50.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
                    num=int(input("enter the number : "))
                      
                    numbers.append(num) 
    print(f"--"*20)
    gr_50 = lambda n: n>=50
    gr_than_50 = list(filter(gr_50,numbers))
    print(f"greater than 50 numbers from given list {gr_than_50}")
fun()