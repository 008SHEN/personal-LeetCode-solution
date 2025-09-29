class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # x*y<k
        count=0
        win=0
        left=0
        total=1
        # if bigger remove the left move forward 
        # when i put     total*=nums[i] or where i should put variables
        for i in range(len(nums)):
            total*=nums[i]
            while total>=k and left<=i :
                # left <= i: 它确保我们永远不会让左指针超出右指针 i，这意味着一个空的或无效的窗口。   # we some time use left<=right make sure the window never go over window maintain has the window avaliable 
                total/=nums[left]

                left+=1
            count+=i+1-left
        return count  
