class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        timetojump = 0  #when to jump 

        maxlen = 0 #max jump 
        jump=0 # and jump step how may step to jump 
        for i in range(len(nums)-1):
             # Or raise an exception depending on your intent
            maxlen=max(maxlen,i+nums[i])
            if i == timetojump: # when is to jump
                jump+=1
                timetojump=maxlen
        return jump 
        