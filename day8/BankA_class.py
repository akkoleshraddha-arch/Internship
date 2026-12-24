class BankAccount:
    def __init__(self):
        self.acc_no=int(input("Enter Account number:"))
        self.balance=int(input("Enter balance:"))

    def print_details(self):
        print(f"Acc_no : {self.acc_no}") 
        print(f"balance : {self.balance}")

    def deposit(self):
        self.dep_amount=int(input("Enter the deposit amount:"))
        self.total_balance=self.dep_amount+self.balance 
        print(f"total_balance :{self.total_balance}")      

    def withdraw(self):
        self.w_amount=int(input("Enter the withdraw amount:"))
        if self.total_balance>=self.w_amount:
           self.t_bal_w=self.total_balance-self.w_amount
           print(f"total balace sfter withdraw:{self.t_bal_w}") 
        else:
            print(f"dont have sufficint balance.")

b1 = BankAccount()
b1.print_details()
b1.deposit()
b1.withdraw()