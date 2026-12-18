def fun():
    number = [11,22,33,44,55]
    print(f"list= {number}")
    large = number[0]
    for i in number:
     if i>large:
        large=i
    print(f"largest : {large}")    
        
fun()                