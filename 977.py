class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        left = 0   # this set inside nums[left] vaule 
        right = len(nums)-1# -1 becuse it need subtract 0 index , so it can be  5-1 = 4 
        result=[]
        while left <=right:
            if abs(nums[left])>abs(nums[right]):
                
                result.append(nums[left]**2)
                left +=1
            else: 
                
                result.append(nums[right]**2)
                right -=1
        result.reverse()
        return result 




class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        for i in range(len(nums)):
            nums[i]=abs(nums[i]*nums[i])
        nums.sort()

        return nums 
