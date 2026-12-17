sub1 = int(input("Enter sub1: "))
sub2 = int(input("Enter sub2: "))
sub3 = int(input("Enter sub3: "))
avg=(sub1 + sub2 + sub3) / 3
print(f"avearge = {avg}")
if avg>=90 and avg<=100:
    print(f"Grade = A")
elif avg>=80:
    print(f"Grade = B")
elif avg>=70:
    print(f"Grade = C") 
else:
    print(f"Grade = Fail")       

    