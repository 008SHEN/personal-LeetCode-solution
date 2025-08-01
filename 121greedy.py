# greedy algorithm makes the best choice at each step with the hope that these local best choices will lead to a global optimum (best overall result).
# for each step:
#     pick the best choice available now
#     update the answer (or variables)
# There is no fixed "formula", like a math equation.
# Instead, greedy uses this pattern (logic):
# You want to give someone amount = 43, and you have coin types:
# coins = [25, 10, 5, 1] (like U.S. coins)

# What’s the least number of coins to give?

# 💡 Greedy Steps:
# You always pick the biggest coin that is <= the remaining amount.
# | Step | Coin Picked | Remaining Amount |
# | ---- | ----------- | ---------------- |
# | 1    | 25          | 43 - 25 = 18     |
# | 2    | 10          | 18 - 10 = 8      |
# | 3    | 5           | 8 - 5 = 3        |
# | 4    | 1           | 3 - 1 = 2        |
# | 5    | 1           | 2 - 1 = 1        |
# | 6    | 1           | 1 - 1 = 0 ✅ Done |
end =6
total=0
vaule= 1
x=1
while x<=end:
    vaule+=1
    total+=vaule
    x+=1
print(total)


class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        !prices =[7,1,5,3,6,4]
        buy = prices[0]
        profit = 0
        ### just find most small number then use max number subtract it 

        for i in range(1, len(prices)):
            if buy >prices[i]:# if is biggeer then replace the bigger to smaller like prices [i]
                # finf smaller vaule this first run  if is bigger mean will have profit not is mean dont have profit 
                #prices[i] is sell \
                # buy only move when is small vaule  so is not check like one by one loop like for loop , is chek condation 
                buy = prices[i] #so it update the vaule buy =1 
                # then it can find smallest vaule 

            else:
                a = prices[i] - buy  # need create sort of store system 
                if a > profit:
                    profit = a # this set up profit vaule if this bigger the older one 
                    #it add 

        return profit



    
        profit=0
        buy=prices[0]
        for i in range(1,len(prices)):
            if buy>prices[i]:
                buy=prices[i]
            else:
                profit=prices[i]-buy
                if profit>maxprofit:
                    maxprofit=a
        return profit 