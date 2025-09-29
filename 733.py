image = [
  [1, 1, 1],
  [1, 1, 0],
  [1, 0, 1]
]

sr = 1
sc = 1
row = len(image)
col = len(image[0])
l=sr
r=sc

for i in range(row):
    for j in range(col):
        print("i =", i, "j =", j)  # debug
        if i == l and j == r:
            print("Match:", image[i][j])



class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        row = len(image)
        col = len(image[0])
        l = sr
        r = sc
        original = image[sr][sc]

        if original == color:
            return image
            # if is like all same vaule it just return image to prevent infinlty loop  must have 

        def dfs(i, j):
            if i < 0 or i >= row or j < 0 or j >= col or image[i][j] != original:
                return 0
                # this end the recursion
            else:
                image[i][j] = color
                return dfs(i-1,j)+dfs(i+1,j)+dfs(i,j+1)+dfs(i,j-1)

        for i in range(row):
            for j in range(col):
                if i == l and j == r:
                    dfs(i, j)

        return image