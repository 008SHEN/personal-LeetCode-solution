class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        E=[]
        O=[]
        for i in nums:
            if i%2==0:
                E.append(i)
            else:
                O.append(i)
        return E+O
        BEST WAY 
        