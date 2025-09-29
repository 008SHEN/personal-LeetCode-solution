class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxt=0
        seen=set()
        row=len(grid)
        col=len(grid[0])
        count=0
        maxb=0
        def dfs(i,j):
            if i<0 or i >=row or j<0 or j>=col or grid[i][j]!=1:
                return 0
            if (i,j) in seen:
                return 0 
            else:
                seen.add((i,j))
                count=1
                count+=dfs(i-1,j)
                count+=dfs(i+1,j)
                count+=dfs(i,j-1)
                count+=dfs(i,j+1)
                return count # becuse we have this return count that 
                # each time dfs(i-1,j) this part check ites neighbors will add
                #and becuse count =1  in dfs(i-1,j) so we it back to the perious 
                 # count+=dfs(i-1,j) can be 1+1  or 
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1 and (i,j)not in seen:
                    maxb=max(maxb,dfs(i,j))
        return maxb
        
