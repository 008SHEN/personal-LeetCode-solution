# Prefix（前缀）：当前位置左边所有数的积。

# Suffix（后缀）：当前位置右边所有数的积。
#When i = 2, nums[2] = 3
#answer[2] = nums[0] * nums[1] * nums[3] = 1 * 2 * 4 = 8
# So the result is built from:

# the left side of 3: nums[0] and nums[1] → 1 × 2 = 2

# the right side of 3: nums[3] → 4
#answer[2] = (left product) × (right product) = 2 × 4 = 8
[1234]
#prefix = [1, 1, 2, 6]
#suffix = [24, 12, 4, 1]
#answer[i] = prefix[i] × suffix[i]
n=len(nums)
answer = [1] * n #this = answer = [1, 1, 1, 1]  # 4 elements, all set to 1 this create the size of list



class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        output=[] # this go time numbers that nums[i]left side only only get the left side , 
        pre=1      # set the 1 is becuse there is not number before 1 so you set to 1 , 1x1 =1 ,        #this get the left product 
        for i in range(len(nums)):
            output.append(pre) # beucse it append before the function pre*=nums[i] so it can auto skip the last element 
            pre*=nums[i] 

        suffix=1 # this get the right product 

        for i in reversed(range(len(nums))):
            output[i]*=suffix 
            suffix*=nums[i]
        return output 




def productExceptSelf(nums):
    n = len(nums)
    answer = [1] * n  # Start with [1, 1, 1, ..., 1]

    # Step 1: Calculate left (prefix) product
    prefix = 1
    for i in range(1, n):
        prefix *= nums[i - 1]    # use previous element
        answer[i] = prefix       # store left product

    # Step 2: Calculate right (suffix) product
    suffix = 1
    for i in range(n - 2, -1, -1):  # loop from second last to first
        suffix *= nums[i + 1]       # use next element
        answer[i] *= suffix         # multiply with right product

    return answer


class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        output = [1] * n
        
        prefix = 1
        for i in range(1, n):
            prefix *= nums[i - 1]
            output[i] = prefix
        
        suffix = 1
        for i in reversed(range(n)):
            output[i] *= suffix
            suffix *= nums[i]
        
        return output
