def fun():
    num =(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
    print(f" tuple : {num}")
    even=()
    for i in num:
        if i % 2 == 0:
            even=even + (i, )
            
    print(f"even numbers: {even}")
fun()    
