# 1. When you slice with s[i : i + n] (length = n),
# You must stop the loop at:len(s) - n + 1 
# so that i + n - 1 stays inside the string.
 # very importent 

 #for loop 
 # Inside the loop, you can run as many lines of code as you want, and they will run once per loop — that includes:

# assigning variables (aa = a[i:i+3])

# checking conditions (if aa == bb)

# adding to counters (count += 1)

# printing, returning, etc.
def string_pair_match(a, b):
    count = 0
    short = min(len(a), len(b))
    for i in range(short - 2):
        aa = a[i:i+3]
        bb = b[i:i+3]
        if aa == bb:
            count += 1
    return count

print(string_pair_match("abcdef", "abcxyz"))

#/////   
nums = [10, 20, 30] # i =0 nums [i]=10
def sum3(nums):
    x = 0
    for i in range(len(nums)):
        x += nums[i]
        return x

         # sum the values, not indices
        # 🔹 i is the index — the position in the list. 
 #nums[i] is the value at that position in the list.
def rotate_left3(nums):
    return nums[1:] + [nums[0]]
# use [nums[0]] this is to put that 0 index number in to the list add in  
# if you just nuse [nums[0] it just add number = 1  and nums [1:]is list not numers       [nums[0]]  →  makes  →  [1]
def max_end3(nums):
    max1 = max(nums[0], nums[2])
    return [max1] * 3 # so this can be list if you use [] but if you use max1 it just print out number 
def has23(nums):
  return 2 in nums or 3 in nums  # this will find inside the number if there is 2 or 3 it return 
# has23([2, 5]) → True   has23([4, 5]) → False
#if runs no matter what.

#elif runs only if the previous if was False. elif only run the if is false 
# sum function is for like list or tupe etc not for numbers '
# Given a non-negative number "num", return True if num is within 2 of a multiple of 10. Note: (a % b) is the remainder of dividing a by b, so (7 % 5) is 2. See also: Introduction to Mod


# near_ten(12) → True
# near_ten(17) → False
# near_ten(19) → True
def near_ten(num):
  return num % 10 <=2 or num%10>=8
# this can find the num that  check if a number is 1 or 2 away from any multiple of 10 
#rounded_up = i + (x - i % x)  this for round go up
#rounded_down = i - (i % x) this is for round go down formulas 
# number % 10 always gives you the last digit of the number.   use % alwys get the last number !!!! for example 67%10 = 7 33%10=3 
def round_sum(a, b, c):
    return round10(a) + round10(b) + round10(c)

def round10(num):
    x = num % 10
    if x >= 5:
        return num + (10 - x)  # round up
    else:
        return num - x         # round down



#Return True if the given string contains an appearance of "xyz" where the xyz is not directly preceeded by a period (.). So "xxyz" counts but "x.xyz" does not.


# xyz_there('abcxyz') → True
# xyz_there('abc.xyz') → False
# xyz_there('xyz.abc') → True

def xyz_there(s):
    for i in range(len(s) - 2):
        if s[i:i+3] == 'xyz':
          if i == 0 or s[i - 1] != '.':
            return True
    return False

nums = [1, 5, 3, 5, 7, 5, 2]

max_val = max(nums)

count = 0
while count < 2 and max_val in nums:
    nums.remove(max_val)
    count += 1

print(nums)  # Output: [1, 3, 5, 2]
# this can remove just 2 max number 
# we use remove function , it can remove one element each time 
def sum13(nums):
    total = 0
    skip = False
    for i in range(len(nums)):
        if skip:
            skip = False
            continue
        if nums[i] == 13:
            skip = True  # skip the next number
            continue
        total += nums[i]
    return total

    #this can skip  the 13 and the next number and is call "Python control flow with flags" !!!!!!!!!!!!!
    accounts = [[1,2,3],[3,2,1]] this is the number 
  def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        total=[]
        for i in accounts:
            x=sum(i)
            total.append(x)
        return max(total)
# this use append to add the number which is add element  in list 


class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        total = 0
        output=[]
        for i in nums:
            total+=i
            output.append(total)
        return output 
# this can do [1 2 3 4 ]
# out is 1 3 6 10 
# to change element in string we can use this way 
str1= " bbs"
new = "s"+str1[1:]
print(new) # this be sbs 
# or we use str1.replace("bbs","c")
nums[1,2,3,4]
len(nums)# this will count the element not the index !!!! so is 4 
#nums index will go 0 1 2 3  
#!!!!!!! for 
# i in nums is loop the vaule insdie list like [1,2,3,4] so the i is the vaule and for i in range( len(nums ))is loop the index 0 1 2 3 the i is index 
#when you want index infromation use for i in len(nums ) but when you for i in nums is just loop the element you wont know the index location of each one
  for i in range(1,(len(nums))):
 nums[i] == nums[i - 1] 
use this one rather then i+1 



for i in range(5, -1, -1):   # this will output 543210   
    print(i)



(5, 0, -1):this print 1234
