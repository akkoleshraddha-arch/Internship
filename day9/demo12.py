#Given a list of integers, use filter() to extract all odd numbers.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
                num=int(input("enter the number : "))
                  
                numbers.append(num)
    print(f"--"*20)
    odd_num=lambda n : n%2==1
    odd=list(filter(odd_num,numbers))
    print(f"even numbers from exixting list :{odd}")
fun()