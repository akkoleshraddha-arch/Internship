#Given a list of numbers, use filter() to extract numbers divisible by 3.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
                    num=int(input("enter the number : "))
                      
                    numbers.append(num) 
    print(f"--"*20)
    v_3 = lambda n: n%3==0
    div_by_3 = list(filter(v_3,numbers))
    print(f" numbers divisible by 3 from given list {div_by_3}")
fun()