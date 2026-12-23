def fun():
    temp=[1,2,3,4,5,6,7,8,9,10]
    print(f"temperature in celsius: {temp}")
    fahrenheit=lambda n : (n*9/5)+32
    new_list=list(map(fahrenheit,temp))
    print(f"temperature in fahrenheit: {new_list}")
fun()