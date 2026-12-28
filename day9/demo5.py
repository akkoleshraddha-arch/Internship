#Given a list of integers, use map() to convert all numbers into strings.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
        num=int(input("enter the number : "))
            
        numbers.append(num)
    
    print(f"--"*20)
    
    print(f"using map :")
    string_c =lambda n : str(n)
    string1=list(map(string_c,numbers))
    print(f"string converting: {string1},type={type(string1)}")
fun()