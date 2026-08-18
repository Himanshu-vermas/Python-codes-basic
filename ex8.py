# 8. Create a BankAccount class with:
# 	account_no
# 	name
# 	balance
# Create methods:
# 	deposit()
# 	withdraw()
# 	display_balance()
# Use a constructor to initialize the account.

class BankDetail:
    def __init__(self,accno, name, balance):
        self.accno=accno
        self.name= name
        self.balance= balance


    def deposit(self, account,amt):
        if self.accno == account:
            self.balance += amt
            print("Rs.", amt, "is credited")
        else:
             print("Invalid account number ")


    def withdraw(self, account,amt):
        if self.accno == account:
            if amt <= self.balance:
                self.balance -= amt
                print("Rs.", amt, "is debited ")
            else:
                print("Insufficient balance ")
        else:
                print("Invalid account number ")

    def display(self,account):
        if self.accno==account:
            print("Account number = ",self.accno)
            print("Name = ",self.name)
            print("Balance = ",self.balance)
        else:
            print("Invalid account number : ")
obj= BankDetail(101, "Himashu", 1000)
while True:
     print("""
        press 1. for deposite
        press 2. for withdraw
        press 3. for display
        press 4. for  exit
""")
     ch=int(input("Enter your choice : "))
     if ch==1:
        accno=int(input("Enter the account number : "))
        amt=int(input("Enter the amount : "))
        obj.deposit(accno,amt)
     elif ch==2:
        accno=int(input("Enter the account number : "))
        amt=int(input("Enter the amount : "))
        obj.withdraw(accno,amt)
     elif ch==3:
        accno=int(input("Enter the account number : "))
        obj.display(accno)
     elif ch==4:
          break
     else :
          print("You enterd wrong choiuce : ")