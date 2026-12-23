def fun():
    l1=[1,2,3,4,5]
    l2=[1,2,3,4,5]
    print(f"l1 : {l1},l2 : {l2}")
    sum=lambda n1,n2:n1+n2
    sum_list=list(map(sum,l1,l2))
    print(f"sum of both list: {sum_list}")
fun()    