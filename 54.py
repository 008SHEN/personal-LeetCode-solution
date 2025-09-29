class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        row = len(matrix)
        col = len(matrix[0])
        output = []
        
        top = 0
        bottom = row - 1
        left = 0
        right = col - 1
        
        while top <= bottom and left <= right:
            # → move right
            for c in range(left, right + 1):
                output.append(matrix[top][c])
            top += 1# we second time it hit top =2 it break becuase the while condation 
            # this mean the top part vaule 123 is been iterate top line 

            # ↓ move down
            for r in range(top, bottom + 1):
                output.append(matrix[r][right])
            right -= 1 
            # then it move down so the most right side that line 369 is been iterate

            # ← move left
            if top <= bottom: # iYou're moving left (→) across columns

# But you're reading from one fixed row: bottom

# So if top > bottom, it means we’ve already used that row earlier in the spiral

# So we need to skip this move, or we’ll repeat values
liek → 1 2 3  
↓ 6 9  
← 8 7  
↑ 4  
→ 5 if you dont have both if condation it will kee run after 5 , but 5 is last element 
# the top is 2 , bottom =1 left =2 right =1 
                
                #  the bottom line 
                for c in range(right, left - 1, -1): 
                    output.append(matrix[bottom][c])
                bottom -= 1
                # then bottom -1 which mean the bottom part line 789 is in output 

            # ↑ move up
            if left <= right: # this check if left is moved before which is 1 5 9 13 to check those , if > . which mean i t been before 
                for r in range(bottom, top - 1, -1):
                    output.append(matrix[r][left])
                left += 1
                # then  the  4 marked 


        return output
# matrix = [
#     [ 1,  2,  3,  4],
#     [ 5,  6,  7,  8],
#     [ 9, 10, 11, 12],
#     [13, 14, 15, 16]
# ]
 

            #It shrinks the "frame" (boundary) after each loop to avoid repeating already visited numbers
# top → topmost row not yet visited

# bottom → bottommost row not yet visited

# left → leftmost column not yet visited

# right → rightmost column not yet visited
# → Move right (row 0):
# Visited: 1 2 3 4
# Then: top += 1
# New top = 1

# ↓ Move down (col 3):
# Visited: 8 12 16
# Then: right -= 1
# New right = 2

# ← Move left (row 3):
# Visited: 15 14 13
# Then: bottom -= 1
# New bottom = 2

# ↑ Move up (col 0):
# Visited: 9 5
# Then: left += 1
# New left = 1

# then active box left
# [1,1] [1,2]
# [2,1] [2,2]
#why the move right and down dont need that kind if confation ???



# → and ↓ are always the first moves in the spiral loop.

# ← and ↑ might try to revisit already processed rows/columns if we don't check.

# The boundary variables (top, bottom, left, right) are only updated after → and ↓.

# So if we don’t add a condition, ← or ↑ might repeat or go out of bounds once the spiral gets tighter.
        

  left = 0
        right=len(matrix[0])-1
        top=0
        bottom=len(matrix)-1
        output=[]
        
        while left<=right and top<=bottom:
            for c in range(left ,right+1):
                output.append(matrix[top][c])
            top+=1
            for r in range(top ,bottom+1):
                output.append(matrix[r][right])
            right-=1
            if top<=bottom:
                for c in range(right,left-1,-1):
                    output.append(matrix[bottom][c])
                bottom-=1
            if left<=right:
                for r in range(bottom ,top-1,-1):
                     output.append(matrix[r][left])
                left+=1
        return output 
                               

                   