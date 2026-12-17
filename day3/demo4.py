call = int(input("Enter number of call : "))
if call <= 100 :
    bill = 200
elif call <= 150 :
    bill = 200 + (call - 100) * 0.60
elif call <= 200 :
    bill = 200 + (50 * 0.60) + (call - 150) *0.50 
else :
    bill = 200 + (50 * 0.60) + (50 * 0.50) + (call - 200) * 0.40

bill = print(f"Monthly Telephone Bill : Rs.",bill)         