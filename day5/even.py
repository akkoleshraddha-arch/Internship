def num():
    list = [11,22,33,44,55,66]
   
    print(f"list ={list}")
    count = 0
    for i in list:
        if i % 2 == 0:
           count += 1
    print(f"count of even number is: {count} ")
num()    
