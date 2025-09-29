class Solution(object):
    def maxSubArrayLen(self, nums, k):
        dict1 = {0: -1}  # prefix sum 0 at index -1
        # becuse if the list is nums =[0,0,0,1]
        #  then when it hit 1  it will be 1-dict1[curr-k] and 3 -(-1)
        # which can have 4 length so rremember that we need use 
        curr = 0
        max_len = 0
        win=0

        for i in range(len(nums)):
            curr += nums[i]
            if curr not in dict1:
                dict1[curr] = i # set the it location index as the vaule 

            # check if (curr - k) exists
            if curr - k in dict1:
                # max_len = max(max_len, i - dict1[curr - k])
                win=i - dict1[curr - k]

            # store first occurrence of curr
            # if curr not in dict1:
            #     dict1[curr] = i
            max_len = max(max_len, win)

        return max_len
