class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) <= 2:
            return len(nums)
        k=2
        for i in range(2,len(nums)):
            if nums[i] != nums[k-2]:
                nums[k]=nums[i]
                k+=1 # becuse is k+=1 so nums[k] will increate too 
        return k 
        nums =
[0,0,1,1,1,1,2,3,3]
Output
[0,0,1,1,2,3,3]
class Solution(object):
    def removeDuplicates(self, nums):
        if len(nums) <= 2:
            return len(nums)
# #You’re allowed to keep at most 2 copies of each number.
# That means:
# he first and second copy of a number are valid ✅
# The third and more should be skipped ❌
        k = 2# idea how to set it to 2 at beginning is how many you allow to have 
        for i in range(2, len(nums)):
            if nums[i] == nums[k - 2]:  

                continue     # jump out if they are same 
            nums[k] = nums[i] # then update new array  so for loop keep run and skip the if their are 3 same element 
            k += 1
        return k
