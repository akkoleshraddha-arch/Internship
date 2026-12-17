def count_vowels(s):
    count = 0
    for i in s:
        if i in "aeiouAEIOU":
            count = count+1
    return count

s = input("Enter a string: ")
print("Vowels =", count_vowels(s))