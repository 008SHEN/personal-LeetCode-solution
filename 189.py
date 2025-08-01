class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k%=n# get correct  the vaule thats over loop 
        #nums = [1,2,3,4,5,6,7], k = 3
        nums[:] = nums[-k:] + nums[:-k] # -k is at 4
        # you can use this tip to max to min 
        list =[1,2,4,3,9,2,4]
        sorted(list,reverse=True)
        list.sort(reverse=True)
        | Feature              | `list.reverse()` | `reversed(list)`                          |
| -------------------- | ---------------- | ----------------------------------------- |
| Returns              | `None`           | Iterator (needs `list()` to view)         |
| Changes list?        | ✅ Yes (in-place) | ❌ No (original stays the same)            |
| Use with other types | ❌ Only for lists | ✅ Works with lists, tuples, strings, etc. |
