class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        sum1=sum(nums)
        left_s=0
        for i , n in enumerate (nums):
            if left_s==sum1-n-left_s:
                return i 
            left_s+=n
        return -1
Iteration 1: i=0, num=1

left_sum = 0

Right side should be: total_sum - left_sum - num = 28 - 0 - 1 = 27

Check: 0 == 27? ❌

Update left_sum = 0 + 1 = 1
Iteration 2: i=1, num=7

left_sum = 1

Right sum = 28 - 1 - 7 = 20

Check: 1 == 20? ❌

Update left_sum = 1 + 7 = 8
Iteration 3: i=2, num=3

left_sum = 8

Right sum = 28 - 8 - 3 = 17

Check: 8 == 17? ❌

Update left_sum = 8 + 3 = 11

Iteration 4: i=3, num=6

left_sum = 11

Right sum = 28 - 11 - 6 = 11

Check: 11 == 11 ✅ Found pivot index!

Return i = 3.