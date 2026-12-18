def fun():
    number = [11,22,33,44,55,66,77,88,-2,-3,-4,-5]
    print(f"list ={number}")
    pos = 0
    neg = 0
    
    
    for num in number:
        if num> 0:
            pos +=1
           
        elif num<0:
            neg += 1

    print(f"count of positive numbers: {pos}")
    print(f"count of negative numbers: {neg}")       
fun()