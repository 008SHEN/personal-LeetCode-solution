stack is s=[123] it update and remove from last index  start at 3 backward
the queues is check and  remove from the first index element start at 1   
en queeue you use append add number to queues from 3 , s.append(4)
dequeue pop from  pop from first index 
you alway do    if stack: this check if the stack has the element 
then use      stack.pop () this will aviod the loop to pop empty arry 
form collections import Deque
q= Deque()
print(q)
q.append(4)
q.apped(6)
output will be deque([5,6])  use deque can add number from first index
q.popleft() use popleft can pop the 5 
q.pop() will pop from right the last element index 
q[0] this can peek check what is in there 
check quesiton 20 



Without nested function you need crearte 2 fuction for s and t 
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack_s = []
        for c in s:
            if c != "#":
                stack_s.append(c)
            elif stack_s:
                stack_s.pop() # this will pop the perioves directory 
                
        stack_t = []
        for c in t:
            if c != "#":
                stack_t.append(c)
            elif stack_t:
                stack_t.pop()
                
        return "".join(stack_s) == "".join(stack_t)
with nested fucntion only 1 works and if there are more input this nested is the best so use it when there are mutiple differeent input 
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(k):
            stack = []
            for c in k:
                if c != "#":
                    stack.append(c)
                elif stack:
                    stack.pop()
            return "".join(stack)

        return build(s) == build(t)

check 844 own soluton 
71 good one 
the "break" only stop the nearest for loop  in nest loop it stop the nest loop not outer 
. The basics of extend

extend takes an iterable (string, list, tuple, etc.) and unpacks it into the list.

out = [1, 2]
out.extend([3, 4])     
print(out)   # [1, 2, 3, 4]

out.extend("hi")      
print(out)   # [1, 2, 3, 4, 'h', 'i']
go search about extend 
print("123".isdigit())   # True
print("12a3".isdigit())  # False
print("".isdigit())      # False (empty string)
print("٠١٢٣".isdigit())  # True (even Arabic-Indic digits count!)
python isdigit() is only check is number or words
394
class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        num_stack = []     # numbers
        str_stack = []     # strings
        curr = []          # current building string (list of chars)
        num_str = ""       # collect digits as string

        for ch in s:
            if ch.isdigit():
                num_str += ch    # build number string
            elif ch == "[":
                # push the number and current string
                num_stack.append(int(num_str))   # convert from string to int 
                str_stack.append(curr)
                num_str = ""   # reset for next number
                curr = []
            elif ch == "]":
                # repeat the string
                # num_stack = [3, 7, 2]
            
                k = num_stack.pop()   # k = num_stack.pop()     # removes 2, returns 2 this will pop and assgin the number to k  
                auto remove auto assgin value 
                # print(k)                # 2
                # print(num_stack)        # [3, 7]   <-- last element gone
                prev = str_stack.pop()
                prev.extend(curr * k)   # extend with repeated substring
                curr = prev
            else:
                curr.append(ch)

        return "".join(curr)
    checj 150