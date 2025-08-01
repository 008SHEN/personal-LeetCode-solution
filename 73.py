class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        row = len(matrix)
        col=len(matrix[0])
        mark1=[]
        mark2=[]
        
        for r in range(row):
           
            for c in range(col):
                if matrix[r][c] == 0:
                    mark1.append(r)
                    mark2.append(c)
                
        for r in range(row):
            for c in range(col):
                 if r in mark1 or c in mark2:
                            matrix[r][c] =0