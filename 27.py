class Solution(object):
    def removeElement(self, nums, val):
        k = 0 
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k]=nums[i] # use this to replace updare the old arry 
                k+=1 
        return k 
nums =
[3,2,2,3]
val =
3
[2,2] output 