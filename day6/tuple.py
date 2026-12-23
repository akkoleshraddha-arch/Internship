def fun():
    tuple = (11,22,33,44,55,66,77,88,99,100)
   
    print(f"tuple : {tuple}")
    print(f"first number: {tuple[0]}")
    *n1,n2=tuple
    print(f"last number: {n2} ")
    print(f"reverse tuple: {tuple[::-1]}")
    print(f"length of tupke: {len(tuple)}")
fun()