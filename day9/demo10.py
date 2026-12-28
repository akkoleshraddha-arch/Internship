#Given a list of numbers, use map() to return a list where each number is multiplied by 5.
def fun():
   numbers =[]
   n=int(input("enter how many numbers in list :"))
   for i in range (n):
          num=int(input("enter the number : "))
          
          numbers.append(num)
   print(f"--"*20)  

   mul_10 = lambda n : n*5
   num1=list(map(mul_10,numbers))
   print(f"after multiply by 10 : {num1}")
fun()