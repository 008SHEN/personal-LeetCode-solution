

# money=500
# nickname=bufan
# name=input("enter you name ")
# def qurry():
    
#     name=2 # this is local
#     global nickname  # this print out nicek name 

#     print(f"hello{name}, and your nick is {nickname} you blance is {money}")


# qurry()

# name="global"
# def gree():

#     return name=("local")
# print(name )


# x = "global"

# def outer():
  
#     def inner():
       
#         print("inner sees:", x)  # local wins
#     inner()

# outer()
# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance   # object has its own balance
#     def deposit(self, amount):
#         self.balance += amount   # modify this object’s balance
# a = BankAccount(500)
# class Bank:
#     def __init__(self, money):
#         self.tag = "VIP"    # attribute

#     def tag_func(self):     # method, different name
#         return 1
# Usage:

# python
# Copy code
# d = Bank(200)
# print(d.tag)       # "VIP"  (attribute)
# print(d.tag_func())# 1      (method)

class bank:
    def __init__(self,money):
        # self.name=name
        # self.accout=account
        self.id=id # id is fine becuse python has build in id ()  thi will return memory 
        self.mone=money
        self.tag=tag
        self.b=b

    
    def mm(self,balance):
        self.mone+=balance
    def add(self,a,b):
        self.mone+=(a+b)
        return self.mone
    def tag(self):
        return 1
d=bank(money=200)


x=d.add(4,5)
print(x)
print(d.mone)
print(d.tag)

