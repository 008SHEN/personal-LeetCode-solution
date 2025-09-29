class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        op=[]
        result=0 # int 
        if len(tokens)<=1:
            k="".join(tokens)
            y=int(k)
            return y
        for i in tokens:
            if len(stack)>=2 and i =="+":
                    # a=int(stack[-2])
                    # b=int(stack[-1])
                    result=stack[-2]+stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(result)
                    # what happen if the next op run the top is int not str 
            elif len(stack)>=2 and i =="*":
                    a=int(stack[-2])
                    b=int(stack[-1])
                    result=a*b
                    stack.pop()
                    stack.pop()
                    stack.append(result)
            elif len(stack)>=2 and i =="/":
                    a=int(stack[-2])
                    b=int(stack[-1])
                    test=a/b    
                    result=a//b
                    # if test <0 and test %2 == result %2:
                    #     result=result 
                    if result <0 and test %2 != result %2: 
                        result+=1             
                    stack.pop()
                    stack.pop()
                    stack.append(result)
            elif len(stack)>=2 and i =="-":
                    a=int(stack[-2])
                    b=int(stack[-1])
                    result=a-b
                    stack.pop()
                    stack.pop()
                    stack.append(result)
            else:
                stack.append(int(i))
        return result 
            
