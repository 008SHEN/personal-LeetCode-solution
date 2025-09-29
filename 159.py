class Solution(object):
    def lengthOfLongestSubstringTwoDistinct(self, s):
        """
        :type s: str
        :rtype: int
        """# set1=set()
        maxw=0
        count=0
        temp=""
        left=0
        flag=True
        
        if len(set(s))==1:
            return len(s)
        for i in range(len(s)):
            temp+=s[i]
            # if len(set1)==2:
            #     count+=i-left+1 # 4
            set1=set(temp)
            if i ==len(s)-1:
                if len(set1)==2:
                    count=i-left+1
            if len(set1)>2:
                # ccaab
                count=i-left # ccaa
              
                while len(set(temp))>2:
                    temp=temp[1:]
                  
                    left+=1
                #     # count-=1
                    #move the left point
            maxw=max(maxw,count)
        return maxw
            #remove the left 


