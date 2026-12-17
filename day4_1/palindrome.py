def palindrome(n):
    temp = n
    rev = 0
    while n > 0:
        d = n%10
        rev = rev*10+d
        n = n//10
    if temp == rev:
        return True
    else:
        return False

n = int(input("Enter a number: "))
if palindrome(n):
    print("Palindrome")
else:
    print("Not Palindrome")