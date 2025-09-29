class Solution(object):
    def maxScore(self, cardPoints, k):
        """
        :type cardPoints: List[int]
        :type k: int
        :rtype: int
        """
        we always need to find the window size frist 
        #[1,2,3,4,5,6,1]
        #
        # can go left to right or right to left 
        right=len(cardPoints)-k
        # we need move the window from left to right 
        #but we count the vaules thas not cover by the window , outside window 
        # we first will count the numbers that remove the space 1234 
        #  right=len(cardPoints)-k is 561
    
        left=0
        total=sum(cardPoints[right:])
        # so the total will count from the right side all 3 card
        maxb=0
        res=total # we set the max number start at total which is most right 3 card

        # this way we dont need to count the first sum vaule anymore 
        # when the right move at the end we stop 
        while right<len(cardPoints):
            total+=(cardPoints[left] -cardPoints[right])
            #when we move the winodw  to right , we remove the right side card
            #beucse we the winodw will cover it area and uncover the first index element  

            left+=1
            right+=1
            res=max(total,res)
            # we 
        return res
