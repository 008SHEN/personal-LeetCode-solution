class Solution(object):
    def backspaceCompare(self, s, t):
        def build(string):  # creare in side function and it kae frist build(s) then build(t) a
            # 
            stack = [] # after loop store the build(s) result to  backspacecompare(s) same as t . so the result is return 
            for char in string:
                if char != '#':
                    stack.append(char)  # type a character
                elif len(stack)>0: # make sure there is element can be del  # must have this one becucse if you dont check empy list will cause error 
                    # when you try to del there is not element so must check tis 
                    stack.pop()  # backspace deletes last character  # stack.pop(len(stack)-1)  use this also work 
                    print(stack)   
            return stack #so the result is return to backespacecompare (s) same as t 
        
        # Compare final "typed" versions
     
        return build(s) == build(t) # this is how to start it , 
#      this return   Calls build_s(s) → runs the inner function build_s with s as input.

# Calls build_s(t) → runs build_s again with t as input.

    def backspaceCompare(self, s, t):
        def new(any):
            stack=[]
            for i in any:
                if stack and   i =='#':
                    stack.pop()

                else:
                    stack.append(i)
            for i in range(len(stack)-1,-1,-1) :
                if stack[i]=="#":
                   stack .pop(i)

            
            return stack
        



        return  new(s)==new(t)
