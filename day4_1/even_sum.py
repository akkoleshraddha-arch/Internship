def even_sum(lst):
    s = 0
    for i in lst:
        if i%2 == 0:
            s = s+i
    return s

lst = [1, 2, 3, 4, 5, 6]
print("Sum of even numbers =", even_sum(lst))