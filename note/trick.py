when you do seen=set()
if you want to add the matrix locaiton in the i,j
you must do this way seen.add((i,j)) you need 2 brackets parentheses 
this mean add tape (i,j) in seen()
2.
each time you call dfs(i,j) function it will start recursion 
no need ?return dfs(i,j) return" is not the thing the enable this feature 
3
.dict1 = {"a": 1, "b": 2}
# dict1.clear()
print(dict1) 
# {} this will empty 
from collections import deque
stack = deque([1, 2, 3, 4])
stack.popleft()   # removes 1 in O(1) time
print(stack)      # deque([2, 3, 4])
s = "hello"
this way can update remove the first string 
for i in range(k):
    s=s[i:]  # each time it will remove the first character loop
s = s[1:]   # remove first character
print(s)    # "ello"
stinrg use s="bb" s+="kk "  s= "bbkk"
s = "abab", p = "ab"
problem like those find ab ba ab == p use window way
we can use dict if key and vaule are all same they will be same


s_count = {"b": 1, "a": 1}
p_count = {"a": 1, "b": 1}

print(s_count == p_count)   # ✅ True
for k in s_count.keys():
    b a 
for v in s_count.values():
remember use extend 
out.extend(temp)

always use   b.reverse() use .reverse() dont use k= reversed(b) the k print is obeject memory 


 in python 2 if you do print(3/5) or 3/5 is alway return 0 
which you have to do 3.0/5 to get reutn 0.6
but in python 3 you do 3/5 it returnn 0.6 
write like this 
 set1=set("aeiou") dont write like this set1=set("a","e","o") this is error 
the set can see this ("aeiou")  as 'a','e','i' it can see it indivually 
word = "bbc"
set1 = set()
set1.add(word)
print(set1)
output{'bbc'}
set1 = set(word)   # or loop with add()
print(set1)
output {'b', 'c'}

 word="abd"
left=1

word=word[left:]
this way word can be new word 



dict1 = {0: -1, 1: 3}
dict2 = {0: 33, 4: 3}

dict1 = dict2.copy()
print(dict1)   # {0: 33, 4: 3}
print(dict2)   # {0: 33, 4: 3}


dict1={"b":1,"c":2}
dict2={"c":1,"b":2}
is the same you dont need check their vaule 
we can check if they same or not use if dict1==dict2:
the order doesnt matter and you use if dict1==dict2 this also can check the vaule is same or not 

