class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        dict1={"a":0,"b":0,"c":0}
        count=0
        left=0

        for i in range(len(s)):
            dict1[s[i]]+=1
            while dict1["a"]>0 and dict1["b"]>0 and dict1["c"]>0:
                count+=len(s)-i # as long as there is abc ready the rest the are also count as vaild substring 
                dict1[s[left]]-=1 # delate the left window 
                left+=1 # move the winodw forward 
        return count 
        