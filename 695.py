class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row=len(grid)
        col=len(grid[0])
        maxi=0
        def dfs(i,j):
            if i<0 or i>=row or j<0 or j >=col or grid[i][j] !=1:
                return 0 
            else:
                grid[i][j]=0
                return 1+dfs(i+1,j)+dfs(i,j-1)+dfs(i-1,j)+dfs(i,j+1)
                # each this dfs(i+1,j) is recall each time def dfs(i,j) function 
                # so everytime if one of the nebor have 1 it will run else condation if all 4 0 it return back to for loop to find next start point of dfs 
        
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    maxi=max(maxi, dfs(i,j)) # this is place to call the dfs function 
        return maxi 
    