class Solution:
    # the key is when is negitve we reset to 0 means we del that negitve part 
    #keey add the max 
    def maxSubArray(self, nums: List[int]) -> int:
        maxn=float('-inf')
        curr=0
        for i in nums:
            curr+=i
            maxn=max(maxn,curr)
            if curr<0:
                curr=0
        return maxn 
        