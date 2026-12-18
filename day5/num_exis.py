def fun():
    number = [11,22,33,44,55,66,77,88]
    print(f"list : {number}")
    search = int(input("Enter the search num: "))
    found = False
    
    for num in number:
        
        if num == search:
            found = True
            break
    if found:
                
    
                print(f"The num is exists in a list. ")
    else:
                
                 print(f"The num is not exists in a list.")    
fun()                 