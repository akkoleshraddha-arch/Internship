def is_valid(a, b, c):
    if a+b>c and a+c>b and b+c>a:
        return True
    else:
        return False

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if is_valid(a, b, c):
    print("Valid Trangle")
else:
    print("Invalid Trangle")