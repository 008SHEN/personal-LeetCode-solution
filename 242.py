class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        x= sorted(s)
        c = sorted(t)

        m1={}
        m2={}
        for i in range(len(s)):
            m1[i]=x[i]
        # print(m1)
        for j in range(len(t)):
            m2[j]=c[j]
        # print(m2)


        if m1==m2:
            return True
        if m1 !=m2:
            return False
             

        
