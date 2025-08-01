class Solution(object):
    def threeSum(self, nums):
        output = []
        nums.sort()
        n = len(nums)

        for i in range(n):
            if nums[i] > 0:
                break  # No point in checking further
            if i > 0 and nums[i] == nums[i - 1]:
                continue  # Skip duplicate first elements
            #the i is most left the low is left +1 and height is most right 

            low = i + 1  
            height = n - 1
             
            while low < height:
                sum1 = nums[i] + nums[low] + nums[height]

                if sum1 == 0:
                    output.append([nums[i], nums[low], nums[height]])
                    low += 1
                    height -= 1

                    # Skip duplicate second and third numbers
                    while low < height and nums[low] == nums[low - 1]:
                        low += 1
                    while low < height and nums[height] == nums[height + 1]:  # height is +1  becuse is from bigger to small
                        height -= 1

                elif sum1 < 0:
                    low += 1
                else:
                    height -= 1  # Fix: this was `+= 1` before — incorrect!

        return output



