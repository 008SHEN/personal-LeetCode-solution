class Solution(object):
    def matrixReshape(self, mat, r, c):
        """
        :type mat: List[List[int]]
        :type r: int
        :type c: int
        :rtype: List[List[int]]
        """
        row=len(mat)
        col=len(mat[0])
        new=[]
        out1=[]
        outnew1=[]
        if row*col != r*c:   # if row time col != the input given which is r and c time it return matbecuse it  can not rebuild
            return mat

        for r1 in range( row):
            # out=[]
            
            for c1 in range( col):
                out1.append(mat[r1][c1])
                # this creat whole line 

            
            # out1.append(out)
        # return out1        
        
        for i in range(r):
            outnew=[]

            for j in range(c):  
                outnew.append(out1[0]) # this will keep append the first element inside out1element 
                out1.remove(out1[0])     # then use remove to remove the old element that way can add the rest new numbers
                # like insdie out1[1,2,3,4] after remove the outnew1 will be [1]and out1wil be [2,3,4] and next time the outnew1 will be [1,2]
                #out1 be [3,4]
            outnew1.append(outnew) 
        return outnew1
                
mat = [[1,2],[3,4]], r = 1, c = 4
Output: [[1,2,3,4]]


Input: mat = [[1,2],[3,4]], r = 2, c = 4
Output: [[1,2],[3,4]]
 