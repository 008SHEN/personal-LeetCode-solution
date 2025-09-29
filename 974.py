class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        #sum/ k 
        dict1={0:1}
        curr=0
        count=0
        for i in nums:
            curr+=i
            r=curr%k
            if r in dict1:
                count+=dict1[r]
            if r not in dict1:
                dict1[r]=1
            else:
                dict1[r]+=1
           
        return count
If two numbers have the same remainder when divided by k, their difference is divisible by k.
Their difference (the subarray between them) is divisible by k.
“Divisible by k” = “same remainder mod k”

That’s the reason we store remainders, not full sums.
nums = [2,3,1], k = 3

Prefix sums: [2, 5, 6]
Remainders: [2, 2, 0]

At index 0: remainder 2 → store {0:1, 2:1}

At index 1: remainder 2 again → found subarray [3] divisible by 3 (because prefix[1]-prefix[0] = 3)

At index 2: remainder 0 → found subarray [2,3,1] divisible by 3

So counting same remainders directly gives us subarrays divisible by k.

.
so we neec tcount the same prefix reminder , if the curr == prefix reminder is mean between them the vaule is the same . is the answer