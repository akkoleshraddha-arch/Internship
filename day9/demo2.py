#Given a list of integers, use map() to create
#  a new list containing the cube of each number.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
        num=int(input("enter the number : "))
        
        numbers.append(num)
    print(f"--"*20) 
    cube=lambda n: n**3
    c_val=list(map(cube,numbers))
    print(f"list:{numbers}")
    print(f"squ_val:{c_val}")
fun()