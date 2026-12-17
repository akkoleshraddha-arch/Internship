def largest(lst):
    big = lst[0]
    for i in lst:
        if i > big:
            big = i
    return big

lst = [10, 25, 15, 40, 30]
print("Largest =", largest(lst))