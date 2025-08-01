class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        r=0
        count=0
        for i in nums:
            if count ==0:
                r=i
            if i ==r:
                count+=1
            else:
                count-=1
        return r
nums= [2,2,1,1,1,2,2]
Output
2
Initialize:

count = 0

candidate = None

# Loop through the array:

# If count == 0, set the current number as the candidate

# If the current number is equal to the candidate, increase count

# Otherwise, decrease count

# At the end, the candidate is the majority element (guaranteed by the problem).
s = Solution()
print(s.majorityElement(nums))
 Boyer-Moore Majority Vote Algorithm
# Purpose: Efficiently find the majority element in a list (element that appears more than ⌊n/2⌋ times).
class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        r=0 # this is the number that use to count 
        count=0# this count how many time the same number show up
        
        for i in nums: # loop inside element 
            if count ==0: # this for reset if like candidate has benn balanced 
            # like [3,2,3,2] then r= 2 not 3 anymore 
            
                r=i
            if i==r: 
                count+=1
            else: 
                count-=1
        return r
