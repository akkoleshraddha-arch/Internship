#Given two lists of equal length, use map() to create a new list containing the product of corresponding
#elements.
def fun():
     n1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
     n2=[10,20,30,40,50,60,70,80,90,100]
     print(f"list1:{n1},list2:{n2}")
     
     p1=lambda num1,num2: num1*num2
     pro_of_2_list=list(map(p1,n1,n2))
     print(f"product of two list :{pro_of_2_list}")
fun()