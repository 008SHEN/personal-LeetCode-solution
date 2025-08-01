class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        max_reach = 0
        #Keeps track of the farthest index you can reach while looping through nums.
        # i is max lengh of this end of jump game 
        for i in range(len(nums)):
            if i>max_reach: #if like we eatch loop run you if you max walk can reach to 3 but loop is loop until 4 and which mean you cant reach to the end 
            # if road is bigger than your walk 
                return False 

            max_reach = max(max_reach, i + nums[i]) # this can store perous biggest vaule  like if is 3 = max_reach , i= 2 + nums[i]= 0  then it say max_reach is 3 
            #i + nums[i] = how far you can jump from the current position.

#max_reach = the farthest you've been able to jump from any position before.

        return True

