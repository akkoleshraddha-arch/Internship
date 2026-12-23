def fun():
    prices=[10000,20000,30000,40000,50000,60000,70000,80000,90000,10000]

    print(f"list:{prices}")
    discount=lambda n:n-10/100
    discount_list=list(map(discount,prices))
    print(f" 10% discount in list:{discount_list}")
fun()    