class Solution(object):
    def maxSatisfied(self, customers, grumpy, minutes):
        """
        :type customers: List[int]
        :type grumpy: List[int]
        :type minutes: int
        :rtype: int
        """
        # when is 1 we remove vaule
        #0 skip the vaule 
        l=0
        base=0
        grumpy_vaule=0
        # we store the vaule for grumpy 
        # if is bigger than mines we need remove it
        # if is  smaller we increase 
        win=0

        max_window=0
        for r in range(len(grumpy)):
            win+=1
            if grumpy[r]==1:
                grumpy_vaule+=customers[r]
            else:
                base+=customers[r]
            if win>minutes: # if window lengh is > minutes we move left 
            # this makesure we move window size from left and right moveforward
                if grumpy[l]==1: # if is 1 which we need remove  it 
                # 
                    grumpy_vaule-=customers[l]
                l+=1
                win-=1

            max_window=max(max_window,grumpy_vaule)
        return base+max_window  
