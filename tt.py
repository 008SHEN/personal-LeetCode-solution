#for i in range () inside () only can use number cant use  other list 
# so you cant use for i in range( nums) you only can use for i in range len(nums )
 




# str1 = 'shen,nafub1,lol'
# v = str1[5:10] [::-1]
# print(v)
# str1.split(",")[1].replace["1"," "] [:: -1] # it can r
# def missing_char(str, n):
#     return str.replace(str[n]," ") # access index is use str[1]or str[3]to access 
# x = missing_char('kitten',1)
# print(x)

# def string_bits(str):
#   return str.replace(str[1],"")
# x = string_bits('hello'
# )
# print(x)


# def array_count9(nums):
#   c=0
#   for i in nums:
#     if i==9:
#      c =c+1 
      # this is how to store count 
# use 9 in nums to find the number in the array 
# Given an array of ints, return True if one of the first 4 elements in the array is a 9. The array length may be less than 4.
# nums = [1, 1, 2, 3, 1]

# result = any(nums[i:i+3] == [1, 2, 3] for i in range(len(nums)-2))
# print(result)  # → True
# any id key words that return any number in loop 

# array_front9([1, 2, 9, 3, 4]) → True
# def array_front9(nums):

#     if 9 in nums[0:4] :
#       return True 
#     else :return False

nums = [1, 2, 3, 4, 5]

# Note: iterate with length-2, so can use i+1 and i+2 in the loop
# for i in range(len(nums)-2):
#   print(nums[i], nums[i+1])

# def array123(nums):
#     for i in range(len(nums) - 2):  # this contol how many time  it run whole loops in this cause is 0 1 2 this is the total  loop can run and the it run next if contdation to check 
#         # fist loop for i in range (inside i =0 )  num[i]=1 num[i+1]=2, num[i+2]=3 second loop for i in range (inside i =1) num [i]=2 num[i+1]=3 num[i+2]4
#         if nums[i] == 1 and nums[i+1] == 2 and nums[i+2] == 3:
#             return True
#     return False
def array123(nums):
    return all(i in nums for i in [1, 2, 3])



strs = ["flower","flow","flight"]
for i in strs:
    print(i)
