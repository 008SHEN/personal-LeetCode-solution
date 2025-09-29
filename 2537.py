class Solution(object):
    def countGood(self, nums, k):
        """
        Counts the number of "good" subarrays in nums.
        A subarray is "good" if it contains at least k pairs of equal elements.
        """
        n = len(nums)            # Total number of elements in nums
        freq = {}                # Dictionary to keep track of frequency of each number in current window
        pairs = 0                # Total number of equal pairs in the current window
        left = 0                 # Left index of sliding window
        ans = 0                  # Total number of good subarrays found

        # Loop through nums using 'right' as the right end of the sliding window
        for right in range(n):
            x = nums[right]      # Current number being added to the window

            # Add x to the frequency map
            if x not in freq:
                we can dont use freq[x]=1 assgin 1 becuse we need 2 same vaule in loop can count as pair 
                so first time see it set to 0 the next time is 1 becuse we put +=1 after  pair add vaule 
                then when there pair is bigger or equal we shrink the left side vaules and 
                use ans as answer beucse ke k=1 for list [3234] the loop at 323 index2 and the rest the subarry 3234 is also vaild , so is good


                freq[x] = 0      # Initialize count if x is not in the map
            pairs += freq[x]      # Adding x forms freq[x] new pairs (because each previous x can pair with this one)
            freq[x] += 1          # Increment frequency of x after forming pairs

            # Shrink window from the left while the window already has at least k pairs
            while pairs >= k:   we need do >= 
                # All subarrays starting at 'left' and ending at 'right, right+1, ..., n-1' are good
                ans += (n - right)  # Count all these subarrays at once

                # Remove nums[left] from window to try smaller windows
                y = nums[left]
                freq[y] -= 1         # Decrease frequency since y is leaving the window
                pairs -= freq[y]     # Remove the pairs contributed by y after decrement
                                      # (new freq[y] after removal tells how many pairs we remove)
                left += 1             # Move left end of window right

        return ans                  # Return total number of good subarrays
class Solution(object):
    def countGood(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        dict1 = {}   # frequency map
        pairs = 0    # number of equal pairs in current window
        left = 0
        ans = 0

        for right in range(n):
            x = nums[right]

            # add nums[right] into window
            if x not in dict1:
                dict1[x] = 0
            else:
                pairs+=dict1[x]
                dict1[x]+=1

            # shrink window while we already have enough pairs
            while pairs >= k:
                for example list =[1,2,2,3,2]
                when it at index 2 which is 2 
                the pairs is 1 now , and we use while
                keep remove the left until the index 1 values 2 is removeed which mean until the pair remove the that dict[left] values 
                we use while loop keep remove 

                ans += (n - right)

                y = nums[left]
              
                dict1[y] -= 1
                pairs -= dict1[y]   # remove pairs linked to y
                left += 1

        return ans
if k =2 but only triple count one pair for list like this [ 2,2,2,2,1,1,1,] it will have the dict1[nums[right]] == 3 
which >=2 and when is at index 3 we dont shirnk until the next pair exciste