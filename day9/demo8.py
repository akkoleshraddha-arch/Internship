#Given two lists of equal length, use map() to create a new list containing the sum of corresponding
#elements.

def fun():
     n1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
     n2=[11,22,33,44,55,66,77,88,99,100]
     print(f"list1:{n1},list2:{n2}")
     
     sum1=lambda num1,num2: num1+num2
     sum_of_2_list=list(map(sum1,n1,n2))
     print(f"sum of two list :{sum_of_2_list}")
fun()