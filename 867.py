class Solution(object):
    def transpose(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
    #    Input: matrix = [[1,2,3],[4,5,6]]
    #         Output: [[1,4],[2,5],[3,6]]
        row = len(matrix)
        colum=len(matrix[0])
        result = []# use one more 
      
        for c in range(colum):
            new_row=[] # this part is rest 
            for r in range(row):
                new_row.append(matrix[r][c]) # this print out 1,4    
            result.append(new_row) # and put it in to result which become [1,4],
        return result 
        