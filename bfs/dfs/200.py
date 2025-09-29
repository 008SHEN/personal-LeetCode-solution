
leetcode 200 
this  dfs(i-1,j)+dfs(i+1,j)+dfs(i,j-1)+dfs(i,j+1) ,means to check the at that point around it if there is 1 go deep, will keep call those 4
to check if the up or down or right left have the 1. if none it jump back for for loop , if have 1 call it and check at that point around it has 1 or not
then keep going until not 1 left 
t

grid = [
  ["1", "1", "0"],
  ["0", "1", "0"]
]
# Step 1: Outer loop starts

# i = 0, j = 0 → we see "1".

# Increase count = 1.

# Call dfs(0, 0).

# Step 2: DFS(0,0)

# grid[0][0] = "1", so mark it visited: grid[0][0] = 0.

# Now explore neighbors:

# dfs(-1,0) → out of bounds → return.

# dfs(1,0) → grid[1][0] = "0" → return.

# dfs(0,-1) → out of bounds → return.

# dfs(0,1) → grid[0][1] = "1"` → go deeper.

# Step 3: DFS(0,1)

# grid[0][1] = "1", so mark it visited: grid[0][1] = 0.

# Explore neighbors:

# dfs(-1,1) → out of bounds → return.

# dfs(1,1) → grid[1][1] = "1"` → go deeper.

# dfs(0,0) → already 0 → return.

# dfs(0,2) → grid[0][2] = "0"` → return.

# Step 4: DFS(1,1)

# grid[1][1] = "1", so mark it visited: grid[1][1] = 0.

# Explore neighbors:

# dfs(0,1) → already 0.

# dfs(2,1) → out of bounds.

# dfs(1,0) → already 0.

# dfs(1,2) → already 0.

# All done → return.

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row=len(grid)
        col=len(grid[0])
        count=0
        # if 1 count 1 keep search until no 1 left connect up downleftright
        def dfs(i,j):
            if i<0 or i >= row or j <0 or j>=col or grid[i][j] != "1"  :
                  # those condation hit will back to call bcak to hidden stack
                # if you want to count how many 1 you can change 
                #grid[i][j] != "1"  this to !=2 or != any number 
                #that way else never run and it cant change the 1 neighbor
                #to 0 anymore
               
                return 0 # aslong as you reutrn 0 will aviod infinite loop 
                # return 0 just stop the call recurison 
            else:
                grid[i][j]=0
                return dfs(i-1,j)+dfs(i+1,j)+dfs(i,j-1)+dfs(i,j+1)


        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    count+=1
                    dfs(i,j)
        
        return count
    






    class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row=len(grid)
        col=len(grid[0])
        count=0
        visit=set()
        # if 1 count 1 keep search until no 1 left connect up downleftright
        def dfs(i,j):
            if i<0 or i >= row or j <0 or j>=col or grid[i][j]=="0"or (i,j) in visit  :
                  # those condation hit will back to call bcak to hidden stack
                # if you want to count how many 1 you can change 
                #grid[i][j] != "1"  this to !=2 or != any number 
                #that way else never run and it cant change the 1 neighbor
                #to 0 anymore
                返回之前的位置 if it hit the condation 
               
                return  # aslong as you reutrn 0 will aviod infinite loop 
                # return 0 just stop the call recurison 
            else:
                visit.add((i,j))
                dfs(i-1,j)
                dfs(i+1,j)
                dfs(i,j-1)
                dfs(i,j+1)
                # not need return we just make sure the all 1 location add in visit 


        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1"and (i,j)not in visit :


                    #

                       # reason we have  (i,j) not in visit is becuse
                    # is big island and if you dont mark it for example
                    #dfs go 0,0 but the 2 for loop loop atr 0,1 is 1 . so dfs go 
                    #and count increase , so is error becuse you inculde the visited small land and we need count big island 
                    count+=1
                    dfs(i,j)
        
        return count
    
grid = [
  [0,1,0,0],
  [1,1,1,0]
]
New island starts at (0,1)
dfs(0,1) -> add to seen
  dfs(-1,1) -> STOP (water/bounds)
  dfs(1,1) -> add to seen
    dfs(0,1) -> STOP (visited)
    dfs(2,1) -> STOP (water/bounds)
    dfs(1,0) -> add to seen
      dfs(0,0) -> STOP (water/bounds)
      dfs(2,0) -> STOP (water/bounds)
      dfs(1,-1) -> STOP (water/bounds)
      dfs(1,1) -> STOP (visited)
      dfs(1,0) -> DONE, backtrack
    dfs(1,2) -> add to seen
      dfs(0,2) -> STOP (water/bounds)
      dfs(2,2) -> STOP (water/bounds)
      dfs(1,1) -> STOP (visited)
      dfs(1,3) -> STOP (water/bounds)
      dfs(1,2) -> DONE, backtrack
    dfs(1,1) -> DONE, backtrack
  dfs(0,0) -> STOP (water/bounds)
  dfs(0,2) -> STOP (water/bounds)
dfs(0,1) -> DONE, backtrack

dfs(0,1)
 ├─ dfs(-1,1) → STOP
 ├─ dfs(1,1)
 │   ├─ dfs(0,1) → STOP (visited)
 │   ├─ dfs(2,1) → STOP
 │   ├─ dfs(1,0)
 │   │   ├─ dfs(0,0) → STOP
 │   │   ├─ dfs(2,0) → STOP
 │   │   ├─ dfs(1,-1) → STOP
 │   │   └─ dfs(1,1) → STOP (visited)
 │   │   (done backtrack)
 │   ├─ dfs(1,2)
 │   │   ├─ dfs(0,2) → STOP
 │   │   ├─ dfs(2,2) → STOP
 │   │   ├─ dfs(1,1) → STOP (visited)
 │   │   └─ dfs(1,3) → STOP
 │   │   (done backtrack)
 │   (done backtrack)
 ├─ dfs(0,0) → STOP
 └─ dfs(0,2) → STOP
(done backtrack)


