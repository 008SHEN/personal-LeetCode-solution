[r-1][c-1]  [r-1][c]  [r-1][c+1]
[r][c-1]    [r][c]    [r][c+1]
[r+1][c-1]  [r+1][c]  [r+1][c+1]
directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1),  (1, 0), (1, 1)
]   this is basicly you use it to subtract the vaule on it by 1 to find their neighbors

class Solution:
    def gameOfLife(self, board):
        # Step 1: Get number of rows and columns
        rows = len(board)
        cols = len(board[0])

        # Step 2: Make a copy of the original board
        copy_board = []
        for r in range(rows):
            new_row = []
            for c in range(cols):
                new_row.append(board[r][c])  # copy each value
            copy_board.append(new_row)  # add row to copy
# We use copy_board[...] instead of board[...] because:

# We are still reading the original state

# The real board is being updated — so we don’t want to mess up the logic while checking
        # Step 3: Define 8 directions to check all neighbors
        directions = [
            (-1, -1), (-1, 0), (-1, 1),  # top-left, top, top-right
            (0, -1),           (0, 1),   # left,        right
            (1, -1), (1, 0), (1, 1)      # bottom-left, bottom, bottom-right
        ]

        # Step 4: Loop through each cell
        for row in range(rows):
            for col in range(cols):
                # Step 4.1: Count live neighbors
                live_neighbors = 0  # start from 0 ///use to reset 

                for direction in directions:
                    dr = direction[0]  # row offset 
                    dc = direction[1]  # column offset
                    #first time which is direction 0 
                    # direction = (-1, -1)
                    # dr = direction[0] = -1
                     # dc = direction[1] = -1
                    #  second time  direction 2 . 
                    # direction = (-1, 0)
                    # dr = -1
                    # dc = 0
                    neighbor_row = row + dr # the 
                    neighbor_col = col + dc
                    # this for loop will check all 8 neighbors 

                    # Check if neighbor is inside the board
                    # if is bigger rows or cols is not range not inside 2d ,if is smaller than 0 thats out index as well

                    if (0 <= neighbor_row < rows) and (0 <= neighbor_col < cols):
                        if copy_board[neighbor_row][neighbor_col] == 1:
                            live_neighbors += 1  # count live neighbor

                # Step 5: Apply the 4 Game of Life rules

                # If current cell is alive (1)
                if copy_board[row][col] == 1: # after check the 
                    # Rule 1: Dies if fewer than 2 live neighbors
                    # Rule 3: Dies if more than 3 live neighbors
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[row][col] = 0  # cell dies
                    # Rule 2: Lives if 2 or 3 neighbors (do nothing)

                # If current cell is dead (0)
                else:
                    # Rule 4: Becomes alive if exactly 3 live neighbors
                    if live_neighbors == 3:
                        board[row][col] = 1  # cell becomes alive





class Solution:
    def gameOfLife(self, board):
        rows = len(board)
        cols = len(board[0])
        # Create a copy, og board will update by itself copy version can decide to see who live die 
        copy_board = []
        for r in range(rows):
            row = []
            for c in range(cols):
                row.append(board[r][c])
            copy_board.append(row)
            # all 8 sweet neighbors 
        directions = [
            (-1, -1), (-1, 0), (-1, 1),  # top-left, top, top-right
            (0, -1),           (0, 1),   # left,       , right
            (1, -1), (1, 0), (1, 1)      # bottom-left, bottom, bottom-right
        ] # use curr number to do trick 
        for row in range(rows):
            for col in range(cols):
                live_neighbors = 0  
                #  Check all 8 neighbors
                for d in directions:
                    neighbor_row = row + d[0]
                    neighbor_col = col + d[1]
                    # Make sure neighbor is inside the board
                    if 0 <= neighbor_row < rows and 0 <= neighbor_col < cols:
                        # If the neighbor cell is alive in the original board, count it
                        if copy_board[neighbor_row][neighbor_col] == 1:
                            live_neighbors += 1

                if copy_board[row][col] == 1: # aft
                   
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[row][col] = 0  
                else:
                
                    if live_neighbors == 3:
                        board[row][col] = 1  
