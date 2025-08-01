class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        

        count = 1# must be 1 beucse when loop check nums[0] is 1 vsnums[1] is 1
        # as my condation if nums[i] == nums[i-1] becuse they are same it will skip
        # so alwyas count the first element as unique 
        # and just remember to 1,len(nums) and  nums[i] == nums[i-1]: to check all 
        for i in range(1(len(nums))):
            if nums[i] == nums[i-1]: 
                continue
            nums[count]=nums[i]
                
            count+=1
        return count # this must add under for loop becuse if is inside if it run stop afther first if loop = true
    

        class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # if not nums:
        #     return 0
        
        count = 1  # First element is always unique
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[count] = nums[i]  # this will change the old to new you dont add this wont change the old array 
                count += 1
        
        return count

            