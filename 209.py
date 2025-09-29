class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        total=0
       
        left=0
        right=0
        min_len=len(nums)+1 # make sure this is biggest subarry 
        #make sure line 23 can update the vaule  which mean it start with biggest 
        #number and if there are smaller number update it to windowsize 
        found=False
        
        
        # sort the number from bigger  to small
        for right in (range(len(nums))):
            total+=nums[right]
          
            while total>=target: 
                found = True
                windowsize=right-left+1 # the right is the point it reach and do this way can find the real size , if like right and left is all at 0 index +1 can get the correct length 
                if windowsize<min_len:
                    min_len=windowsize
                total-=nums[left]  #  # remove old left value from total 
                
                #The current total includes the value at nums[left].
                #When you want to move left forward (shrink the window from the left), you have to:
# Remove that old value from total → total -= nums[left]

# Move left index forward → left += 1

# This way, the total now reflects the new smaller window, without the old left element.
                
                 # Try to shrink the window from the left  anbd this part total-=nums[left] run every time the while total >= target: loop runs. 
#  Why shrink the window?
# Because:

# We already know this window is valid (total >= target)

# Now we're trying to find a smaller window that is still valid

# So we keep shrinking from the left while the total is still ≥ target
                left+=1    # !!!!!!   # shift window start forward  #  run every time the while total >= target: loop runs. 
                 # if while total is >= target keep run but if is not go back for loop
        if found:
            return min_len
        else: 
            return 0 
                


class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = 0
        minlen = len(nums) + 1
        total = 0
        windowsize = 0

        for right in range(len(nums)):
            windowsize += 1
            total += nums[right]

            while total >= target:
                minlen = min(minlen, windowsize)
                total -= nums[left]
                left += 1
                windowsize -= 1

        if minlen == len(nums) + 1: #this says if the minlen didnt change 
        #means there is none of the them are equal to it . 
            return 0
        else:
            return minlen
        # dont move left in for loop use +- to remove that old leftvaule 
        #and move left to right by +=1 , and remove the size when by one each time find better 
        # one thing remember move 1 loop find all answers dont need loop many time 

