class Solution(object):
    def isPalindrome(self, s):
         clean = ""

         for char in s:
            if char.isalnum():
                clean += char.lower()
                
         return clean == clean[::-1] # chcek if they are same 
# palindrome is mean either you go left to right or right to left is same 
