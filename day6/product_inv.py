def fun():
    product ={
        "name" :["pencil"],
        "quantities" :[50]
    }
    
    for i in product:
        print(f"{i} :{product[i]}")
    ch =int(input("Enter the purchase product: "))
    if ch in product:
        print(f"name: {product[ch]}")
        print(f"quantities: {product[ch]}")    

fun()
