class Solution(object):
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row=len(grid)
        col=len(grid[0])
        seen=set()
        def dfs(i,j):
            if i<0 or i>=row or j>=col or j <0 or grid[i][j]==0 :
                return 1  # return 1 becuse it hit the side 
            
            if (i,j)in seen:
                return 0
            #this is not change that location to 0 . 
            # is just mark if is at that loaction is will add 0 nothing
            # 
            else:
                seen.add((i,j))
                count=dfs(i,j-1) #this will check each postion  and keep 
                # move until is none 
                count+=dfs(i,j+1)
                count+=dfs(i-1,j)
                count+=dfs(i+1,j)
                return count
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    return dfs(i,j)  # get the full vaule , becuse is 100%one lsland
                # this return the dfs()
                you cant do just return None 
            # the count cant add None is int 

        return dfs(i,j) # then this return back to def islandPerimeter(self, grid):
    
    #
=