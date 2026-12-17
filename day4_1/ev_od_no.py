def fun(num):
    if num % 2 == 0:
        print(f"{num} is even number.")
    else:
        print(f"{num} is odd number.")  
    return num

num = int(input("Enter the number: "))
print(f"number = {num}")
fun(num)      