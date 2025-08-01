class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        output= ""
        # use double for loop to do quesiton like use 1 thing to check whole things also make sure they check same lengh of each string 
        for i in range(len(strs[0])):
            for j in range(1,len(strs)) : # this loop 2time  loop 1 and 2 index in strs which is check flo and flowght , a
                if i>=len(j) or j[i] != strs[0][i]: #each time will check j[i] # always use i >= thing go first to check the line is small or what 
                     # you need come idea what if the line after first shorter 
                     #which you use i >=len(j) to prvent out of range 
                     #["flower","flo","flowght"]
                # j[i] = j[0] = "f"
                #j = "flow" 
                    return output   
                      
            else:
                output+=strs[0][i]
        return output 
    
str = ["flower","flo","flowght"] 


class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        output = ""
        for i in range(len(strs[0])):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[j][i] != strs[0][i]: #-strs[j][i] is like the secound flow  string and i is f inside flow 
                    return output
            output += strs[0][i]
        return output
strs[j] is one of the strings in the list.

len(strs[j]) is the length of that particular string