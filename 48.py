for i in range(n):
    for j in range(i + 1, n):
        # swap matrix[i][j] and matrix[j][i] without tuple unpacking
        temp = matrix[i][j] # so is 0,1
        matrix[i][j] = matrix[j][i] # and 0,1 which is 2 move to 1,0
        matrix[j][i] = temp # and 1,0 move to 0,1 the 4
        # this way can swayp 
# [[1, 4, 7],
#   [2, 5, 8],
#   [3, 6, 9]]  # this is result afhter swap but we dont swap the diagnal which is number 1 5 9 thats main !!! the diagonal never need move around it stay 
matix.reverse()




class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # Step 1: Transpose the matrix
        for i in range(n):
            for j in range(i , n): # if dont use i+1 still work is just skip the diangnal which is 15 9 
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
#                 [
#     [1, 4, 7],
#     [2, 5, 8],
#     [3, 6, 9]
# ]


        # Step 2: Reverse each row
        for row in matrix:
            row.reverse()


class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for r in range(n):
            for j in range(r, n):  # fix: avoid double swapping
                t = matrix[r][j]
                matrix[r][j] = matrix[j][r]
                matrix[j][r] = t
        for row in matrix:
            row.reverse()  # fix: add parentheses to call reverse