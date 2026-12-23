def fun():
    number=[1,2,3,4,5,6,7,8,9,10,-11,-22,-33,-44]
    print(f"list:{number}")
    pos=lambda n:n>=0
    pos_list=list(filter(pos,number))
    print(f" positive num list from number:{pos_list}")
fun()    