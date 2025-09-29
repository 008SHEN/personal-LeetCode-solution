class bank():
    def __init__(self,name,address,school):
        self.name=name
        self.address=address 
        self.school=school 
        # return 34  !!! the constructor cant not return things !!!! 
        # do not write return in side init 
    def change(self,add): 
        self.address+=add 
    def infor(self,a,b,c):
        print(a,b,c)
        # print(f"hello{self.name}the location{self.address}the school{self.school}")

n=bank("bufan",901,"uw")

print(n.name,n.address)
# n.infor("bb",9011,"uuwt")
# print(n.infor)
# n.change(11)
# bank.change(n,11)
# print(n.change) 
# input("please enter your name ")
blance=5000
name=input("please enter your name ")
def saving(num):
    global blance
    blance+=num
    return blance
def deposits(num):
    global blance
    blance-=num
    return blance
def check(password):
    if password ==100:
        print(f"your account has {blance}$")
def main():
    print(f"hello{name}")
    return int(input("enter number "))

while True:
    data=main() # # <--- call main() and store its return value in 'data'
   
    if data ==1:  # # <--- compare the returned value to 1
        num=int(input("please enter the amount you want to save "))
        saving(num)
        continue
    elif data ==2:
        num=int(input(f"please enter amount of deposits"))
        deposits(num)
        continue
    elif data ==3:
        num=int(input(f"please enter your password"))
        check(num)
        continue
    elif data ==4:
        gg=int(input("if you want to quit enter 1 or you want back to main page enter 2"))
        if gg==1:
            break
        else:
            continue
# with return
new_balance = saving(1000)
print(new_balance)  # 6000bu
# ///////////////////
# /////////////////////
# //////////////////////

class BankAccount:
    def __init__(self, name, balance=5000):
        self.name = name
        self.balance = balance

    def saving(self, amount):
        self.balance += amount
        return self.balance

    def deposit(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
        return self.balance

    def check_balance(self, password):
        if password == 100:
            print(f"Your account has ${self.balance}")
        else:
            print("Wrong password!")

def main():
    name = input("Please enter your name: ")
    account = BankAccount(name)
    print(f"Hello {account.name}!")

    while True:
        print("\nOptions:\n1. Save money\n2. Withdraw money\n3. Check balance\n4. Quit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = int(input("Enter the amount you want to save: "))
            new_balance = account.saving(amount)
            print(f"New balance: ${new_balance}")
        elif choice == 2:
            amount = int(input("Enter the amount you want to withdraw: "))
            new_balance = account.deposit(amount)
            print(f"New balance: ${new_balance}")
        elif choice == 3:
            password = int(input("Enter your password: "))
            account.check_balance(password)
        elif choice == 4:
            quit_choice = int(input("Enter 1 to quit or 2 to go back to main menu: "))
            if quit_choice == 1:
                break
        else:
            print("Invalid choice. Try again.")

# Run the program
if __name__ == "__main__":
    main()




class bankaccount:
    def __init__(self, name,balance=0): # we set at start with 0 so have option that when crearte object dont need assgin the value for balance 
        self.name=name
        self.balance=balance
    def saving(self,num):
        self.balance+=num
        x=self.balance
        return  x
    def deposit(self,num):
        self.balance-=num
        return self.balance
    def check(self,password):
        if password ==100:
            print(f"your balance is {self.balance}")
        else:
            print("error")
def main():
    nam=str(input("please enter your name "))
    user1=bankaccount(nam)
    print(f"hello{user1.name}")
    while True:
        print("\nOptions:\n1. Save money\n2. Withdraw money\n3. Check balance\n4. Quit")
        n=int(input("please enter the number 1to 4"))
        if n==1:
            k=int(input("please enter the amount you want to save"))
            user1.saving(k)
            print(user1.balance)
        elif n==2:
             k=int(input("please enter the amount you want to save"))
             m=user1.deposit(k)
             print(m)  
        elif n==3:
            p=  int(input("please enter the password")) 
            user1.check(p)
        elif n==4:
            end1=int(input("if you wnat to stay press 1 or2 close the app"))
            if end1==1:
                break
             

if __name__ =="__main__":
    main()



class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(self.Transaction("Deposit", amount))
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(self.Transaction("Withdraw", amount))
        else:
            print("Insufficient funds!")

    def show_balance(self):
        print(f"{self.name}'s balance: ${self.balance}")
    
    def show_transactions(self):
        print(f"Transaction history for {self.name}:")
        for t in self.transactions:
            t.show()

    # Nested Transaction class
    class Transaction:
        def __init__(self, type, amount):
            self.type = type
            self.amount = amount
        
        def show(self):
            print(f"{self.type}: ${self.amount}")


# Example usage
account = BankAccount("Bufan", 1000)
account.deposit(500)
account.withdraw(200)
account.show_balance()
account.show_transactions()
