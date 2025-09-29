class Solution(object):
    def reverseParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        # stack count the ( location  find ( and ) location then reveersed 
        stack=[]
        output=[]
        for i in range(len(s)):
            if s[i]!=")":
                stack.append(s[i])
            else:
                temp=[]
                while stack and  stack[-1]!="(": # make sure is not out r
                        temp.append(stack[-1])
                        stack.pop()
                if stack and stack[-1]=="(":
                    stack.pop()
                stack.extend(temp)
        return "".join(stack)
l