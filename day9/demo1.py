#Given a list of integers, use map() to
# create a new list containing the square of each number

def fun():
    number = []
    n=int(input("Enter how many element in list:"))
    for i in range(n):
        num=int(input("Enter the elements:"))
        number.append(num)

    sqr=lambda n: n**2
    sqr_v= list(map(sqr,number))
    print(f"list :{number}")
    print(f"sqr list:{sqr_v}")
fun()    
