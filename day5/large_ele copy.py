def fun():
    number = [11,22,33,44,55]
    print(f"list= {number}")
    small = number[0]
    for i in number:
        if i<small:
           small=i
    print(f"smallest = {small}")    
        
fun()                