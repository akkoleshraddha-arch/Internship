#Given a list of integers, use filter() to extract all even numbers.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
            num=int(input("enter the number : "))
              
            numbers.append(num)
    print(f"--"*20)
    even_num=lambda n : n%2==0
    even=list(filter(even_num,numbers))
    print(f"even numbers from exixting list :{even}")
fun()