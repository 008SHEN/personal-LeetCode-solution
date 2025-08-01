class Solution(object):
    def maxArea(self, height):
        maxwater = 0
        leftpoint = 0
        rightpoint = len(height) - 1
        length = len(height)
        

        for i in range(len(height)): 
            if leftpoint >=rightpoint:
                break 

           

            maxheight = min(height[leftpoint], height[rightpoint])
            currwater = maxheight * (rightpoint - leftpoint)

            if currwater > maxwater:
                maxwater = currwater
                #left <right move left 

            if height[leftpoint] < height[rightpoint]:
                leftpoint += 1
            else: # left> right move right 
                rightpoint -= 1

        return maxwater