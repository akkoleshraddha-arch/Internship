#From a list of integers, use filter() to select even numbers, then use map() to square them.
def fun():
   list1 =[]
   n1=int(input("enter how many numbers in list :"))
   for i in range (n1):
        num=int(input("enter the numbers  : "))     
        list1.append(num)
   print(f"--"*20)
   even_num=lambda n:n%2==0
   even=list(filter(even_num,list1))
   print(f"even numbers from exixting list :{even}")
   sq=lambda n: n**2
   square=list(map(sq,even))
   print(f"square of even number using filter and map : {square}")
fun()