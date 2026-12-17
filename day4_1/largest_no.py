def largest_num(n1,n2,n3):
    if n1 > n2 and n1 > n3:
        return n1
    elif n2 > n1 and n2 > n3:
        return n2
    else:
        return n3


n1 = int(input("Enter the First Number: "))
n2 = int(input("Enter the Second Number: "))
n3 = int(input("Enter the Third Number: "))
largest = largest_num(n1,n2,n3)
print(f"largest number among {n1} , {n2} and {n3} = {largest}")
