def count_digit(n):
    count = 0
    while n > 0:
        count = count+1
        n = n//10
    return count

n = int(input("Enter a number: "))
print("Count of digits =", count_digit(n))