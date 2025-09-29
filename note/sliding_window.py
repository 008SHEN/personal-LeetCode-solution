to do sliding window 
remember use while loop . 
window size left right .   
and they are start index 0 


to do two pointer is left start at index 0
right start index [-1]
and move toward to check each other 

check 1456 fixed window sliding window question
remember the window size is alway right-left+1 
and left is always like add or substraction the s[left] to remove and move forward . 
always remove the left extra -= customers[left]   remove the left 
chcek 1052 very tricky 

 # left <= i: 它确保我们永远不会让左指针超出右指针 i，这意味着一个空的或无效的窗口。  
 #  # we some time use left<=right make sure the window never go over window maintain has the window avaliable 
 对于数组问题，当您看到两种不同类型的参数like 1052 question：
 One part is always counted → we can put it straight into a “baseline” variable.
One part is only counted if some condition is true (like inside a window, or if we flip something, or if a rule applies) → we keep it separate in another variable.
we all ways use two vriable to store it with two bucket 
 我们不能将所有内容都存储在一个变量中，因为这样我们就会将保证值和条件值混合在一起→当窗口移动时，您将不知道要保留或减去哪些数字
 1297
计算 从 3 到5 or any number like minnumebr and  maxnumber 的subarry 的发生次数 永远计算最小的 subarry 因为 最小的百分百产生subarry最多次
we always use    if i-left+1>minSize:  the window length is bigger then the fix size we begin to shrink the window back to the right size . 
                word=word[1:]
                left+=1
1423 
不要考虑你选择的牌，而要考虑你没有选择的牌
When sliding window doesn’t work

Negative numbers with sum constraints (≥ or ≤): window move is not monotonic → use prefix sum + hashmap / deque (e.g., 560, 862).

Need maximum in a window at each step (239) → use a monotonic deque, not just sums.

Complex constraints that aren’t “shrink-until-valid”.

check 1423 
we sometime we find the vaule thats not cover not in window insdie we calculate the outer window vaules



///// variable window 
when you do variable window dynamic winodw 
check1358 
like aabcabc you want to check all the substring thats has least one a and b and c
so we can do  aabc then beucse aabca and aabcab aabcabc is all correct so we can do math like  len(aabcabc)-len(aabc) 
which can calculate the rest subarry that has abc (aabc,aabca,aabacabc) simply math same as you rmeove the first become
abcabc same thing check the condation if there are abc in arry , if there is the rest behind is all vaild that have abc subarry
so do math when doing sliding window we do not use loop to loop over all the area we can use math to calcuate the output witout see it 
must check 567 !!!!!!!!!!!!!!!!!!!
when you want to check the input window and target winodw  if they same or not always check after shink 
like this 
if right - left + 1 > n:
   # remvoe the left move forward
then check the same winodw becuse after your shrink you always can check the same length subarry 

      if right - left + 1 == n:
          input dict1== target dict1


class Solution(object):
    def maximumUniqueSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        dict1 = {}   # frequency in current window
        count = 0    # sum of current window
        maxb = 0     # best sum
        left = 0
        for i in range(len(nums)): 
            if nums[i]not in dict1:     # 
                dict1[nums[i]]=1
            else:
                dict1[nums[i]]+=1
            # count+=nums[i]
            while dict1[nums[i]]>1:  # we useally put while at middle check condation / remodify
                dict1[nums[left]]-=1
                count-=nums[left]
                left+=1
                
            count+=nums[i]  we usally put count and max at end 
            maxb=max(maxb,count)
        return maxb
to do the slinding window 
for list [32344]
subarry when [323] is corrcet if the condation as there is two same vaule in subarry 
then whcih mean the rest part is also vaild use len(list)- right which is when it the loop hit 323 index 2 , 
we can use len(list)-curr index=3 which can tell that there is 3 subarry are has 2 value same : 323 3234 32344 /  
chekc 2537 !!!!!
[5,4,3,1,4,3,2,2,4]
比如里面有几个sub arry包含2次3
when we reach at 3143 which mean behind 2,2,4 those 3 subarry is 100 % correct . so we can say there is len(list)-curr = 4 
then we remove the a count values and left element values if they are still has 3 vaule >=2 we still count 
计算sub array condition 时候只要从头到curr index 等于达成目标 所有后面那些index element 肯定也算符合target。
 我们只需要用 len（list） 整个list 减去 当期的位置。然后dict还是老操作 正常减少 left dict values
 思路就是不要想一下字loop全面loop到当前位置，我们能判断什么