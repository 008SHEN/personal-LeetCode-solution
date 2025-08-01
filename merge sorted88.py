# two pointer is like squeez 挤压 is left side number and right side
#number move to center middle . 
# O(n) — Linear Time
#The algorithm takes more time as the input grows. Time increases linearly with the input size.


list2=[2,3,4,5,10,3]
maxn=list2[0]
for i in list2 :
    if i > maxn:
        maxn = i # this replace the old number update to new 

print(maxn)

nums = [-3,-2,-1,2,3,9]

class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        left = 0   # this set inside nums[left] vaule 
        right = len(nums)-1# -1 becuse it need subtract 0 index , so it can be  5-1 = 4 
        result=[]
        while left <=right:
            if abs(nums[left])>abs(nums[right]):
                
                result.append(nums[left]**2)
                left +=1
            else: 
                
                result.append(nums[right]**2)
                right -=1
        result.reverse()
        return result 

nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3

def merge(nums1, m, nums2, n):
    # Pointers (indexes)
    index_nums1 = m - 1               # last actual number in nums1
    index_nums2 = n - 1               # last number in nums2
    index_merged = m + n - 1          # last slot in nums1 (full array length)

    while index_nums2 >= 0:
        if index_nums1 >= 0 and nums1[index_nums1] > nums2[index_nums2]:
            nums1[index_merged] = nums1[index_nums1]
            index_nums1 -= 1
        else:
            nums1[index_merged] = nums2[index_nums2]
            index_nums2 -= 1
        index_merged -= 1

nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        x = m - 1           # pointer for nums1 real data  is index location 
        y = n - 1           # pointer for nums2
        update = m + n - 1  # pointer for merged position

        while y >= 0:
            if x >= 0 and nums1[x] > nums2[y]: # problem is is whlie y loop and if not write x >=0 it will loop until x index -1 which cuase wrong output 
                # when do problems like this dont get negtive vaule 
                nums1[update] = nums1[x]
                x -= 1  # move left in nums1 this is pointer is index move index not element 
            else:
                nums1[update] = nums2[y]
                y -= 1  # move left in nums2
            update -= 1  # always move left in nums1 is to fill out the last empty slot for nums2 in num1 thi 
            # this update -=1 is afther if lese condation it run -=1 to move udpate to left 

    