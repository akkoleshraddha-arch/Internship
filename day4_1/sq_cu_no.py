def square_cube(num):
    square = num ** 2
    cube = num ** 3
    return square, cube

num = int(input("Enter the Number: "))
square, cube = square_cube(num)
print(f"Square of {num} = {square}")
print(f"Cube of {num} = {cube}")

