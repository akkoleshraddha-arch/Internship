#Given a list of prices, use map() to increase each price by 10%.
def fun():
   
    price = [100,200,300,400,500,600,700,800,900]
    print(f"list:{price}")
    print(f"--"*20)
    c1=lambda n:n+n*0.1
    num1=list(map(c1,price))
    print(f"increase 10% discount to each price : {num1}")
fun()