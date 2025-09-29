class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        count1={} # inside look like first loop {a,1} next llop {a,2}
        for i in magazine:
            if i not in count1:
                count1[i]=1
            else:
                count1[i]+=1 # that way it can count is 2 a in side count1 
                # becuse dict only can have non dupclicate vaule so you add vaule 
                # as mark how many a have . 
        
        for j in ransomNote:
            if j not in count1 or count1[j]==0:
                return False 
            count1[j]-=1
       
        return True 


        