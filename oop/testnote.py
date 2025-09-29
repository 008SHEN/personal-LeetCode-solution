# class bank():
#     def __init__(self,name,address,school):
#         self.name=name
#         self.address=address 
#         self.school=school 
#         # return 34  !!! the constructor cant not return things !!!! 
#         do not write return in side init 
#     def change(self,add): 
#         self.address+=add 
#     def infor(self,a,b,c):
#         print(a,b,c)
#         # print(f"hello{self.name}the location{self.address}the school{self.school}")

# n=bank("bufan",901,"uw")
# print(n)
# print(n.name,n.address)
# n.infor("bb",9011,"uuwt")
# print(n.infor)
# n.change(11)
# bank.change(n,11) # the n is the thing  hold self   
# print(n.change)        
# def sum1(num):
#     def add(count):
#         nonlocal num 
#         num+=count
#         # but if you do print(num ) is will return and print out immidenly 
#         return num # you must do return num to return the num to the call 
#     return add
# x=sum1(10)
# # x(22)
# print(x(22)) # you call the x(22)  becuse we used the return num so when do  x(22) it will call  and recived the  return num value which is 32
# # y=sum1(100) # if you do this x will has same value as y and thats why you need self to create their own object 
# num=10
# def sum1(add):
#     global num 
#     num+=add
#     return num  
# y=sum1(10)
# print(y) this will be 20   

# you can see the different with closure nest function vs function . we dont need the global varible num . that way we can aviod to mess global 
# varible becuse is easy to replace or write wrong code if you use global num to create a function . 不会串改

