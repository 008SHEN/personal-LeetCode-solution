class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        map={")":"(","]":"[","}":"{"} # set close bucket as the key i
        stack=[]

        for i in s:
            if i in map:
                if stack and stack[-1]==map[i]: # if the close key vuale is same as curr element pop it and use if stack check if the stack is exsist 
                 # you must use stack[-1] becuse if you use stack[0] or what 
                 # it will get error , becuse you keep add the open bucket use else stack append(i)

                    stack.pop()
                else:
                    return False
            else:
                stack.append(i) # this will keep add open bucket 
        if len(stack) ==0:
            return True
        else:
            return False  

            
        