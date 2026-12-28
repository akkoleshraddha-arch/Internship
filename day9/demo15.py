#Given a list of numbers, use filter() to extract negative numbers.

def fun():
   numbers =[]
   n=int(input("enter how many numbers in list :"))
   for i in range (n):
                       num=int(input("enter the number : "))
                         
                       numbers.append(num) 
   print(f"--"*20)
   neg_num=lambda n : n<0
   negative=list(filter(neg_num,numbers))
   print(f"negative numbers from exixting list :{negative}")
fun()