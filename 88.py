class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        nums1[:]=nums1[0:m] # remove 0 first which mean nums1 become 3 index space then add rest num2 inside 

        for i in range(len(nums2)): 
            nums1.append(nums2[i])
                

        nums1.sort()