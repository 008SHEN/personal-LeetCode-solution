class Solution(object):
    def simplifyPath(self, path):
        # we read the element before / ,set break poiint ,use if it reach / jump to condation so we need loop add "/ " at end that way it can check the element before each "/"
        # then filter use with nest if condation 
        # skip the . , and jump back .. 
        # at end use "/"."/".join at end , to each element , we use "/"to make sure it always start at "/"

        """
        :type path: str
        :rtype: str
        """
        stack=[]
        curr=""
        for i in path+"/":    # it wont add the stack atleast is not / and .. ,.
            if i =="/":
                if curr and  curr =="..":
                    if stack :
                        stack.pop()
                elif curr!="" and curr != '.':
                    stack.append(curr)
                curr=""


            else:
                curr+=i
        return "/"+"/".join(stack) # we need this becuse if we have this "/../" 
        # this can be / becuse we always start with / 
            # becuse the join only join "/ " betwwen the element 
        
     