class Solution(object):
    def minRemoveToMakeValid(self, s):
        """
        :type s: str
        :rtype: str
        """
        

class Solution:
    def minRemoveToMakeValid(self, s):
        stack = []
        s = list(s)  # convert to list so we can modify
        for i, c in enumerate(s):
            if c == '(':
                stack.append(i)  # save index of '('
            elif c == ')':
                if stack:
                    stack.pop()  # matched with '('
                else:
                    s[i] = ''  # unmatched ')', remove it

        # remove remaining unmatched '('
        for i in stack:
            s[i] = ''

        return ''.join(s)
 s = "))(("
这个如果前面有匹配的（ stay 没有移除 
we use stack to store the (  if is ) first but stack dont have matched yet remove it . 

