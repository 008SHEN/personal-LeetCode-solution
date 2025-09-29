class Solution(object):
    def findShortestSubArray(self, nums):
        first, freq = {}, {}
        degree, min_len = 0, len(nums)
        # At each occurrence, the code calculates the length of the subarray from the first occurrence to the current index i (which is the last occurrence seen so far).
        # Using a normal for loop with index i
        for i in range(len(nums)):
            num = nums[i]  # get the value at index i
            
            if num not in first:
                first[num] = i
                # know the first index location 

            if num not in freq:
                freq[num] = 1 # set the curr element as key and count it freq . 
            else:
                freq[num] += 1
                # count freq 
                

            if freq[num] > degree:  # 您发现了一个新的更高的频率→更新degree并重置min_len为当前子数组长度。
                degree = freq[num] 
                min_len = i - first[num] + 1 # do not use min () here becuse #we need find most freq one and min len ,.# if 
                # you use min(minlen.i=fist[num]+1)it will not update the minlen of the most freq , if like if 2 feq line is 3, and nextime most feq is 4 and 
                # #line is 5 won able to update it to   # 您找到了另一个具有相同最大频率的数字→检查当前子数组是否较小，并且min_len仅当它较小时才更新。
                #left +1 the left is the first time it shows, and
            elif freq[num] == degree:
                min_len = min(min_len, i - first[num] + 1)
                # For array [1, 2, 2, 3, 1]:
#1 and 2 are same = degree 
# Both 1 and 2 appear twice → degree = 2.

# Subarray covering all 2s is length 2.

# Subarray covering all 1s is length 5.

# The elif ensures we pick the shorter subarray length = 2.

        return min_len