check 325 leetcode 
560 leetcode
to get length use dict1{0:-1} that way if the full lenght == curr-k we can do for example :k=2 [-2,2,2]   the index 2 is 2 so the lenght is
2- [dict1{curr-k}] which is 2- [-1] =2+1=3 the lenghts is 3 
560 is use dict1{0:1} we always count for exmaple k=1  list =[1] 1-k=0 then i can add 1 in 
dict1[prefix_sum] = how many times we've seen this prefix_sumd ict1 = {0: 1}
{0: 1} 表示：我们在开始之前已经看到一个前缀和为 0（“空前缀
560  dict1 不再存储第一个索引。 而是存储频率