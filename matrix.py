matrix=[[1,2,3],[4,5,6],[7,8,9]]




# 1. Traversal
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        print(matrix[i][j])


Transpose
for i in range(len(matrix)):
    for j in range(i, len(matrix[0])):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
#         What: Swap rows with columns. Set matrix[i][j] = matrix[j][i].
# Why: Used in rotation and other transforms.
. Reverse rows
for row in matrix:
    row.reverse()
DFS/BFS in Matrix
def dfs(i, j):
    if i < 0 or i >= rows or j < 0 or j >= cols or matrix[i][j] != 1:
        return
    matrix[i][j] = -1  # mark visited
    dfs(i+1, j)  # down
    dfs(i-1, j)  # up
    dfs(i, j+1)  # right
    dfs(i, j-1)  # left
from collections import deque

def bfs(i, j):
    queue = deque([(i, j)])
    while queue:
        x, y = queue.popleft()
        if x < 0 or x >= rows or y < 0 or y >= cols or matrix[x][y] != 1:
            continue
        matrix[x][y] = -1  # mark visited
        queue.append((x+1, y))
        queue.append((x-1, y))
        queue.append((x, y+1))
        queue.append((x, y-1))


        # Boundary Handling
        # What: Check if indices are within matrix bounds before accessing elements.
        # Why: Prevents IndexError and ensures safe traversal.

        def is_in_bounds(i, j, rows, cols):
            return 0 <= i < rows and 0 <= j < cols

        # Example usage:
        rows, cols = len(matrix), len(matrix[0])
        i, j = 1, 2
        if is_in_bounds(i, j, rows, cols):
            print(matrix[i][j])

. Dynamic Programming (DP) in Matrix

159 is diagonal 

for i in range(n):
        row_str = []
        for j in range(n):
            if j >= i:
                row_str.append(str(matrix[i][j]))
            else:
                row_str.append("  ")
        print(" ".join(row_str))
    print()
Upper triangle (including diagonal):
1 2 3
  5 6
    9
# if j> which mean inside the element is upperight




    print("Lower triangle (including diagonal):")
    for i in range(n):
        row_str = []
        for j in range(n):
            if j <= i:
                row_str.append(str(matrix[i][j]))
            else:
                row_str.append("  ")
        print(" ".join(row_str))
    print()


Lower triangle (including diagonal):
1      
4 5    
7 8 9
 if j< i is down left beucse just look the number is smaller 1 at 0,0 4 at 1,0 7 at 2,0 